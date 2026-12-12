#!/usr/bin/env python3
"""Compare INAthèque broadcast notices with France episode releases."""

import argparse
import csv
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta
from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import time
import unicodedata
from urllib.error import URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
REVIEWED_MATCHES = Path(__file__).with_name("ina_episode_matches.csv")
CATALOGUE = "https://catalogue.ina.fr/docListe/TV-RADIO/"
COLLECTIONS = ("TVNAT", "TVSAT")
STATUS_FIELD = re.compile(r'<td id="STADIF"[^>]*>(.*?)</td>', re.DOTALL)
STATUS_REPEAT = ("rediffus", "multidiffus")
HALLOWEEN_TITLE = re.compile(
    r"(?:(?:the )?simpsons? hor+or show|treehouse of horror) ([0-9]+|[ivxl]+)$"
)
ROMAN_VALUES = {"i": 1, "v": 5, "x": 10, "l": 50}
RESULT_COUNT = re.compile(r"Enregistrements\s+1\s+à\s+(\d+)\s+sur\s+(\d+)")


def read_page(url, cache_path):
    if cache_path.exists():
        return cache_path.read_text(encoding="utf-8")
    for attempt in range(3):
        try:
            with urlopen(url, timeout=30) as response:
                page = response.read().decode("utf-8")
            cache_path.write_text(page, encoding="utf-8")
            time.sleep(0.25)
            return page
        except URLError:
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def search_window(collection, start, end, cache):
    params = {
        "base_label": collection,
        "itoustext": "Simpson",
        "datdif": f"[{start:%d/%m/%Y} TO {end:%d/%m/%Y}]",
        "sujets_filter": 0,
        "nbLignes": 500,
        "bool_operator": "AND",
    }
    url = CATALOGUE + "?" + urlencode(params)
    path = cache / f"{collection}-{start}-{end}.html"
    page = read_page(url, path)
    if "Le lot résultat est vide." in page:
        return
    counts = RESULT_COUNT.search(page)
    if counts is None:
        path.unlink()
        raise ValueError(f"Unrecognized INA search response: {url}")
    displayed, total = map(int, counts.groups())
    if displayed < total:
        if start == end:
            raise ValueError(f"One day exceeds the INA result limit: {url}")
        middle = start + (end - start) // 2
        yield from search_window(collection, start, middle, cache)
        yield from search_window(collection, middle + timedelta(days=1), end, cache)
        return
    yield page, displayed


def search_collection(collection, start, end, cache):
    for year in range(start.year, end.year + 1):
        yield from search_window(
            collection, max(start, date(year, 1, 1)), min(end, date(year, 12, 31)), cache
        )


class SearchResults(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.cells = None
        self.cell = None
        self.link = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "tr" and "result_line_" in attrs.get("class", ""):
            self.cells = []
            self.link = None
        elif tag == "td" and self.cells is not None:
            self.cell = []
        elif tag == "a" and self.cell is not None:
            href = attrs.get("href", "")
            if href.startswith("https://catalogue.ina.fr/doc/TV-RADIO/"):
                self.link = urlsplit(href)._replace(query="", fragment="").geturl()

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag == "td" and self.cell is not None:
            self.cells.append(" ".join("".join(self.cell).split()))
            self.cell = None
        elif tag == "tr" and self.cells is not None:
            self.rows.append((self.cells, self.link))
            self.cells = None


def title_key(title):
    text = unicodedata.normalize("NFKD", title.casefold()).replace("œ", "oe")
    plain = "".join(char for char in text if not unicodedata.combining(char))
    return " ".join(re.findall(r"[a-z0-9]+", plain))


def episode_title_key(title):
    key = title_key(title)
    halloween = HALLOWEEN_TITLE.fullmatch(key)
    if halloween:
        number = halloween[1]
        if not number.isdecimal():
            values = [ROMAN_VALUES[letter] for letter in number]
            number = str(sum(-value if value < following else value
                             for value, following in zip(values, values[1:] + [0])))
        return f"treehouse of horror {number}"
    key = re.sub(r"\b(1|2)(?:ere|eme|re|e) partie$", r"partie \1", key)
    return key


def read_notices(collections, start, end, cache):
    notices = {}
    for collection in collections:
        count = 0
        for page, expected in search_collection(collection, start, end, cache):
            results = SearchResults()
            results.feed(page)
            if len(results.rows) != expected:
                raise ValueError(f"Expected {expected} rows but parsed {len(results.rows)}")
            count += expected
            for cells, url in results.rows:
                if len(cells) != 9 or not url or title_key(cells[6]) not in {
                    "les simpson", "the simpsons", "les simpsons"
                }:
                    continue
                _, channel, day, hour, _, title, _, _, _ = cells
                broadcast_day = datetime.strptime(day, "%d/%m/%Y").date()
                # French TV listings can use 24:00 and later for the next civil day.
                civil_day = broadcast_day + timedelta(days=int(hour.split(":")[0]) // 24)
                notices[url] = {
                    "notice_url": url,
                    "channel": channel,
                    "broadcast_date": broadcast_day.isoformat(),
                    "time": hour,
                    "civil_date": civil_day.isoformat(),
                    "catalogue_title": title,
                }
        print(f"{collection}: {count} catalogue rows", flush=True)
    return notices.values()


def reviewed_matches(episodes):
    by_title, by_notice = {}, {}
    with REVIEWED_MATCHES.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            episode_id, title, url, scope = (row[field] for field in (
                "episode_id", "catalogue_title", "notice_url", "scope"
            ))
            if not url.startswith("https://catalogue.ina.fr/doc/TV-RADIO/"):
                raise ValueError(f"Expected a direct INA notice URL: {url}")
            if scope == "exclude" and not episode_id:
                index, key = by_notice, url
            elif episode_id in episodes and scope in ("notice", "title"):
                index, key = (by_title, title_key(title)) if scope == "title" else (by_notice, url)
            else:
                raise ValueError(f"Invalid reviewed INA match: {row}")
            if not key or key in index:
                raise ValueError(f"Missing or duplicate reviewed INA match: {row}")
            index[key] = episode_id
    return by_title, by_notice


def match_notices(notices, episodes):
    reviewed_titles, reviewed_notices = reviewed_matches(episodes)
    title_ids = defaultdict(set)
    for episode_id, episode in episodes.items():
        for language in ("en", "fr-FR"):
            title = episode["titles"].get(language)
            if title:
                title_ids[episode_title_key(title)].add(episode_id)

    for notice in notices:
        title = notice["catalogue_title"]
        url = notice["notice_url"]
        if url in reviewed_notices and not reviewed_notices[url]:
            yield "", "disputed_notice", notice
            continue
        episode_id = reviewed_notices.get(url) or reviewed_titles.get(title_key(title))
        match = "reviewed_match"
        if not episode_id:
            candidates = [title_ids[key] for part in [title, *title.split(" = ")]
                          if (key := episode_title_key(part)) in title_ids]
            episode_ids = set.intersection(*candidates) if candidates else set()
            if len(episode_ids) != 1:
                reason = "ambiguous_title" if candidates else "unmatched_title"
                yield "", reason, notice
                continue
            episode_id = next(iter(episode_ids))
            match = "title_match"

        dates = [release["date"] for release in episodes[episode_id].get("releases", [])
                 if release.get("language") == "en" and "date" in release]
        if dates and notice["civil_date"] < min(dates):
            yield "", "before_original", notice
        else:
            yield episode_id, match, notice


def date_review(episode, notices):
    releases = [release for release in episode.get("releases", [])
                if release.get("language") == "fr-FR" and release.get("country") == "FR"
                and "date" in release]
    tv_releases = [release for release in releases if release.get("network") != "Disney+"]
    known = min(tv_releases or releases, key=lambda release: release["date"], default={})
    day = known.get("date", "")
    network = known.get("network", "")
    earliest = notices[0] if notices else {}
    same_day = [notice for notice in notices if day in (notice["broadcast_date"], notice["civil_date"])]
    if network:
        same_day.sort(key=lambda notice: title_key(notice["channel"]) != title_key(network))
    earlier = day and earliest and earliest["civil_date"] < day
    if not notices:
        finding = "no_match"
    elif not day:
        finding = "no_recorded_france_date"
    elif earlier:
        finding = "possible_earlier_television_airing"
    elif network == "Disney+":
        finding = "platform_date"
    elif same_day:
        finding = "same_day"
    else:
        finding = "later_television_only"
    return {
        "recorded_date": day,
        "recorded_network": network,
        "recorded_disney_plus_date": min(
            (release["date"] for release in releases if release.get("network") == "Disney+"),
            default="",
        ),
        "episode_reference_url": episode.get("links", {}).get("wikipedia_fr") or "",
        "match_count": len(notices),
        "earliest_date": earliest.get("civil_date", ""),
        "earliest_channel": earliest.get("channel", ""),
        "earliest_url": earliest.get("notice_url", ""),
        "same_day_channel": same_day[0]["channel"] if same_day else "",
        "same_day_civil_date": same_day[0]["civil_date"] if same_day else "",
        "same_day_url": same_day[0]["notice_url"] if same_day else "",
        "finding": finding,
    }


def write_csv(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def notice_status(url, cache):
    notice_id = urlsplit(url).path.split("/")[3]
    page = read_page(url, cache / f"{notice_id}.html")
    match = STATUS_FIELD.search(page)
    if match:
        return " ".join(unescape(re.sub(r"<[^>]*>", " ", match[1])).split())
    if 'id="DATDIF"' not in page:
        raise ValueError(f"Unrecognized INA notice: {url}")
    return ""


def add_statuses(reviews, broadcasts, cache):
    urls = {
        row["same_day_url"] or row["earliest_url"]
        for row in reviews if row["finding"] in {
            "same_day", "possible_earlier_television_airing", "no_recorded_france_date"
        }
    }
    urls.update(row["earliest_url"] for row in reviews
                if row["finding"] == "possible_earlier_television_airing")
    reviewed_ids = {row["episode_id"] for row in broadcasts if row["match"] == "reviewed_match"}
    urls.update(row["earliest_url"] for row in reviews if row["episode_id"] in reviewed_ids)
    urls = sorted(urls)
    print(f"Reading broadcast status from {len(urls)} direct notices", flush=True)
    with ThreadPoolExecutor(max_workers=4) as executor:
        statuses = dict(zip(urls, executor.map(lambda url: notice_status(url, cache), urls)))

    for row in broadcasts:
        row["status"] = statuses.get(row["notice_url"], "")
    for row in reviews:
        row["earliest_status"] = statuses.get(row["earliest_url"], "")
        row["same_day_status"] = statuses.get(row["same_day_url"], "")
        status = row["same_day_status"].casefold()
        if row["finding"] == "same_day" and any(word in status for word in STATUS_REPEAT):
            row["finding"] = "same_day_marked_repeat"


def audit(notices, output, status_cache=None):
    episodes = {}
    for dataset in ("episodes", "disney-plus-episodes"):
        for path in sorted((ROOT / "data" / dataset).glob("*.json")):
            episode = json.loads(path.read_text(encoding="utf-8"))
            episodes[episode["id"]] = episode
    output.mkdir(parents=True, exist_ok=True)
    ordered = sorted(notices, key=lambda notice: (
        notice["civil_date"], int(notice["time"].split(":")[0]) % 24,
        notice["time"][2:], notice["notice_url"]
    ))
    by_episode = defaultdict(list)
    broadcasts = []
    for episode_id, match, notice in match_notices(ordered, episodes):
        broadcasts.append({"episode_id": episode_id, "match": match, **notice})
        if episode_id:
            by_episode[episode_id].append(notice)
    reviews = [{"episode_id": episode_id, **date_review(episode, by_episode[episode_id])}
               for episode_id, episode in sorted(episodes.items())]
    if status_cache is not None:
        add_statuses(reviews, broadcasts, status_cache)
    broadcast_fields = (
        "episode_id", "match", "notice_url", "channel", "broadcast_date", "time",
        "civil_date", "catalogue_title",
    )
    if status_cache is not None:
        broadcast_fields += ("status",)
    write_csv(output / "broadcasts.csv", broadcast_fields, broadcasts)
    write_csv(output / "episodes.csv", tuple(reviews[0]), reviews)
    matched_count = sum(row["match_count"] > 0 for row in reviews)
    print(f"{matched_count} of {len(episodes)} episodes matched")
    print(dict(Counter(row["match"] for row in broadcasts)))
    print(dict(Counter(row["finding"] for row in reviews)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--start", type=date.fromisoformat, default=date(1989, 12, 17))
    parser.add_argument("--end", type=date.fromisoformat, required=True)
    parser.add_argument("--collection", choices=COLLECTIONS, action="append")
    parser.add_argument("--download-only", action="store_true", help="cache catalogue results only")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify-status", action="store_true",
                        help="read direct notices for candidate discrepancies and same-day airings")
    args = parser.parse_args()
    if args.start > args.end:
        parser.error("--start must precede or equal --end")
    if not args.download_only and args.output is None:
        parser.error("--output is required unless using --download-only")
    args.cache.mkdir(parents=True, exist_ok=True)
    collections = args.collection or COLLECTIONS
    if args.download_only:
        for collection in collections:
            count = sum(size for _, size in search_collection(collection, args.start, args.end, args.cache))
            print(f"{collection}: {count} catalogue rows", flush=True)
    else:
        audit(read_notices(collections, args.start, args.end, args.cache), args.output,
              args.cache if args.verify_status else None)


if __name__ == "__main__":
    main()

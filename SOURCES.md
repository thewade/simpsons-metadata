# Metadata source pages

The JSON files in `data/` are the source of truth for this API. These Wikipedia
lists are reference pages used to check episode facts and links during periodic
manual syncs:

| Reference | Used for |
| --- | --- |
| [English episodes, seasons 1–20](https://en.wikipedia.org/wiki/List_of_The_Simpsons_episodes_%28seasons_1%E2%80%9320%29) | Aired order, original air dates, production codes, English episode articles |
| [English episodes, season 21 onward](https://en.wikipedia.org/wiki/List_of_The_Simpsons_episodes_%28season_21%E2%80%93present%29) | The same fields for later seasons |
| [French episode list](https://fr.wikipedia.org/wiki/Liste_des_%C3%A9pisodes_des_Simpson) | `titles.fr-FR`, `titles.fr-CA`, French episode articles, and French season articles |
| [French article for the 2007 film](https://fr.wikipedia.org/wiki/Les_Simpson%2C_le_film) | The film's shared French and Québec title and French article link |

The existing episode air dates and short first-release dates were migrated into
dated `en` release entries. This migration did not infer country or network from
the source lists. The published `original_air_date` remains derived from the
earliest dated release. Additional regional release details need their own
verification before being added.
The GB/Sky1 and US/FOX details for `s20e14` were supplied by the maintainer.

`links.wikipedia` points to a standalone English episode, season, or movie article.
`links.wikipedia_fr` points to a standalone French episode, season, or movie article. List-page
links belong in this document, not in those per-episode fields. An omitted title
or link means it was not established; a list placeholder such as “Titre
québécois inconnu” is not an episode title. Do not infer a French article URL
from a translated title. Check the link on the list or article page.

## TVDB seasons and episodes

Checked on 2026-11-30. The [TVDB season 0 listing](https://thetvdb.com/series/the-simpsons/seasons/official/0)
provides direct episode pages for all 48 Tracey Ullman shorts, 12 cataloged
Disney+ shorts, the 2007 film, and six Disney+ exclusive episodes kept outside
the numbered seasons. TVDB's [official seasons 1–38](https://thetvdb.com/series/the-simpsons)
provide direct pages for 816 local numbered episode records and all 38 season records.
Verified page IDs are stored in `tvdb`; the guide generates their direct links.
TVDB's episode numbers are not our canonical IDs, and its dates and titles were
not copied into release data. The known differences are listed in
[DISCREPANCIES.md](DISCREPANCIES.md).

TVDB places the six Disney+ exclusive records `sdpe01`–`sdpe06` in season 0.
The two production-coded parts of [*O C'mon All Ye Faithful*](https://thetvdb.com/series/the-simpsons/episodes/10854224)
and [*Extreme Makeover: Homer Edition*](https://thetvdb.com/series/the-simpsons/episodes/11849270)
are each represented by one local record, matching the single TVDB and Disney+
entries. Both production codes and overall numbers remain in plural fields.

The maintainer requested French (France) releases for the Disney+ exclusives.
For `sdpe04`–`sdpe06`, the France Disney+ dates are assumed to match the English
US dates, not independently verified; existing French release dates are retained.
Season 38 episode records were added on 2026-12-06 from the [English season 38 table](https://en.wikipedia.org/wiki/The_Simpsons_season_38), cross-checked against [TVDB's official season 38 list](https://thetvdb.com/series/the-simpsons/seasons/official/38) and the [Wikisimpsons season 38 list](https://simpsonswiki.com/wiki/Season_38). The first nine already aired entries have their US/FOX release dates, production codes, and overall numbers. Entries 10–15 have verified English titles and TVDB IDs, but their listed future dates are schedules, not completed releases. Their production codes, releases, and overall numbers remain omitted pending verification. All fifteen numbered episodes follow the established `16:9` aspect-ratio rule. The first eight have verified standalone English Wikipedia episode links; the ninth currently redirects to the season article, so its episode link is omitted.
The 2007 film keeps [TVDB season 0 episode 50](https://thetvdb.com/series/the-simpsons/episodes/355231)
as its `tvdb` identifier and has a separate `links.tvdb_movie` destination for
the linked [TVDB movie record](https://thetvdb.com/movies/the-simpsons-movie).
That movie record supplies the film's US English theatrical release date of
2007-07-27, also used as the canonical domestic `release_date`. The [French CNC
film record](https://www.cnc.fr/professionnels/visas-et-classification/118302)
confirms a French theatrical release on 2007-07-25. The US premiere on
2007-07-21 in Springfield, Vermont, was supplied by the maintainer and is
corroborated by [contemporaneous coverage](https://www.foxnews.com/story/the-simpson-movie-debuts-in-springfield-vermont).
The 2007-07-27 French-Canadian theatrical date was supplied by the maintainer;
it has not been independently checked. The imported unqualified film date was
2007-07-26, with no market recorded in the legacy source.

## Simpsons Archive episode pages

Checked on 2026-11-02. The [Simpsons Archive episode guides](https://www.simpsonsarchive.com/episodeguide/season1.html)
provide direct episode links for seasons 1–12 and the first ten entries in
[season 13](https://www.simpsonsarchive.com/episodeguide/season13.html). The
guide links were matched to 279 existing episode records by production code and
stored as `links.simpsons_archive`. Some guide `.html` links redirect to `.txt`
capsules; the guide's URL is retained. The separately verified
[`DABF06.txt` capsule](https://www.simpsonsarchive.com/episodes/DABF06.txt)
adds `s13e11`, for 280 links total. The old `legacy.SNPP` values remain as
historical source data, including the mistyped `episodea/3F19.html` path in
`s07e22`; its new link follows the [season 7 guide](https://www.simpsonsarchive.com/episodeguide/season7.html).
The later [season guides](https://www.simpsonsarchive.com/episodeguide/season14.html)
list episodes without individual links, so those records have no archive link.

## Refresh the French titles and links

The current French sync used [revision 240864494](https://fr.wikipedia.org/w/index.php?title=Liste_des_%C3%A9pisodes_des_Simpson&oldid=240864494),
downloaded on 2026-11-01. The sync matched all 801 existing numbered episode
records and added 801 French episode article links and 38 French season article
links. It filled 14 `fr-FR` and seven
`fr-CA` titles and corrected four existing `fr-FR` titles. The three production
code disagreements in `s24e19`, `s24e20`, and `s37e15` were initially left
for separate review. The season 24 pair was later corrected after the
[Simpsons Archive season 24 guide](https://www.simpsonsarchive.com/episodeguide/season24.html)
confirmed `RABF13` for `s24e19` and `RABF12` for `s24e20`.

For a later sync, save the **rendered HTML** of the French list, review the dry
run, then apply and validate:

```sh
mkdir -p dist
curl -L 'https://fr.wikipedia.org/wiki/Liste_des_%C3%A9pisodes_des_Simpson' -o dist/wiki-fr.html
python scripts/sync_wikipedia_fr.py --html dist/wiki-fr.html
python scripts/sync_wikipedia_fr.py --html dist/wiki-fr.html --apply
python -m unittest discover -s tests -v
python scripts/build.py
```

In PowerShell, replace the first two lines with
`New-Item -ItemType Directory -Force dist | Out-Null` and
`Invoke-WebRequest -Uri 'https://fr.wikipedia.org/wiki/Liste_des_%C3%A9pisodes_des_Simpson' -OutFile 'dist/wiki-fr.html'`.

The script matches existing episode records by overall episode number, verifies
their season episode number, and matches season records by season number. It
updates only known French titles and article links.
It reports production code disagreements without changing those fields. Review
the resulting diff and update the revision and date above when syncing again.

## Refresh regional episode release dates

`scripts/sync_wikipedia_fr_releases.py` reads each episode's known
`links.wikipedia_fr` article through the [MediaWiki Action API](https://www.mediawiki.org/wiki/API:Revisions)
and extracts `USA`, `France`, and `Québec` dates from its episode infobox. It
records the article revision ID, proposed changes, and any identity or date
disagreement in `dist/wiki-fr-release-report.json`. API responses are cached in
`dist/wiki-fr-release-cache/`. Both paths are ignored by Git.

```sh
python scripts/sync_wikipedia_fr_releases.py --refresh --as-of 2026-11-02
# Review dist/wiki-fr-release-report.json before merging:
python scripts/sync_wikipedia_fr_releases.py --offline --as-of 2026-11-02 --apply
python -m unittest discover -s tests -v
python scripts/build.py
```

Replace `--as-of` with the date of a later sync, or omit it to use the local
current date. The cutoff keeps announced future broadcasts out of actual
`releases`. A cached run (`--offline`) reproduces the reviewed proposal without
another network request; `--refresh` downloads new revisions. The tool verifies
season, episode number, production code, and existing English date where
available. If the article's USA date disagrees but its identity fields match,
the tool uses its regional dates while preserving the existing English entry.
If identity is uncertain, or a regional date precedes the recorded original
release, it leaves that date for manual review in the report. A France entry
with separate Disney+ and W9 dates keeps both releases and their networks.

On 2026-11-02, before the Disney+ episodes were separated from the season
dataset, the report covered 803 distinct articles for 809 episode records. It
merged dates into 802 records, including 810 France and 346 Québec release
entries, and identified the US country for 786 existing English releases. Seven
records had unresolved article identity/date disagreements. Two France dates
were earlier than the existing original release, and one Québec broadcast was
still in the future; those dates were not merged. Review the report again when
refreshing the sources.

### Simpsons Park cross-check

On 2026-12-12, the [episode guide](https://simpsonspark.com/guide-des-episodes)
supplied 798 direct episode-page references for 797 records. Coverage includes
all 794 numbered episodes from `s01e01` through `s37e08` and the first three
full-length Disney+ exclusives. The combined `sdpe01` record links to part one
in `links.simpsonspark` and part two in `links.simpsonspark_part_2`.

For future refreshes, take each URL from the guide row and match by production
code, checking the overall number, titles and US date against the local record.
For `s25e15`, the overall number, titles and US date established the match
despite the code difference. Compare French guide titles with `fr-FR`; consult
individual episode pages for regional dates and Québec titles. The
[discrepancy log](DISCREPANCIES.md#simpsons-park-episode-guide-cross-check-2026-12-12)
records the observed conflicts and coverage gaps.

The [Simpsons Park episode guide](https://www.simpsonspark.com/guide-des-episodes)
and its individual episode pages also provide a secondary source for dates. On
2026-11-02, their season/episode numbers, production codes, and flag-marked
broadcast dates were checked for the seven records that the MediaWiki importer
could not identify confidently, and for the two France dates that preceded the
original release. The nine records have a direct `links.simpsonspark` URL.
The site distinguishes US, France, Québec, Belgium, and Disney+ dates; a
Belgium date was not treated as a France release. Its Disney+ dates are recorded
as France releases with `network: "Disney+"` when the linked French episode page
shows that platform. No Québec date was inferred from a French-language title.

| Episode | Added regional dates from its Simpsons Park page |
| --- | --- |
| [s07e01](https://www.simpsonspark.com/episodes/qui_a_tire_sur_mr_burns_partie_2) | France 1996-01-27 |
| [s12e15](https://www.simpsonspark.com/episodes/homer-fait-la-grve-de-la-faim) | France 2001-10-11 |
| [s12e16](https://www.simpsonspark.com/episodes/la-brute-et-les-surdous) | France 2001-10-15 |
| [s14e15](https://www.simpsonspark.com/episodes/homer-patron-de-la-centrale) | France 2003-12-27 |
| [s28e13](https://www.simpsonspark.com/episodes/phatsby-le-magnifique-2-2) | France 2019-01-12; Québec 2018-01-18 |
| [s31e20](https://www.simpsonspark.com/episodes/prtres-en-guerre-deuxime-partie) | France Disney+ 2020-10-02; Québec 2021-03-11 |
| [s33e07](https://www.simpsonspark.com/episodes/a-serious-flanders%C2%A0-parts-2) | France Disney+ 2022-10-05; Québec 2022-11-17 |
| [s36e06](https://www.simpsonspark.com/episodes/courts-mtrages-au-fminin) | France Disney+ 2025-01-24 |
| [sdpe01, part 2](https://www.simpsonspark.com/episodes/un-nol-sous-hypnose-partie-2) | France Disney+ 2024-12-17 |

The French Wikipedia infoboxes for the multi-part episodes sometimes describe
only the first part. Simpsons Park has separate pages for both parts, allowing
the second parts to be matched by production code and episode number. Where the
two sources disagree, the source-specific dates and links above document the
choice. The MediaWiki importer will continue to report those discrepancies.

### INAthèque France television catalogue (checked 2026-12-12)

The [INA TV–Radio catalogue](https://catalogue.ina.fr/) provides episode-level
notices with the broadcast title, channel, local date and time, and broadcast
status where available. Search both **TV Nationale** and **TV Satellite & TNT**.
Use the episode title or search for `Simpson` on a specific broadcast date.
The catalogue supports shareable results URLs. Store the verified individual
notice URL in `links.ina` after matching the series and episode, using the
synopsis or original title when available. Check the broadcast status before
using a date as a premiere. A repeat can confirm a broadcast and its title on
that date while leaving the premiere open.

| Record | France broadcast evidence | INA notice |
| --- | --- | --- |
| [s17e03](data/episodes/s17e03.json) | Serial piégeurs, Canal+, 2006-09-24 at 17:21:11, encrypted first broadcast | [3181255.001](https://catalogue.ina.fr/doc/TV-RADIO/TV_3181255.001/serial-piegeurs) |
| [s22e07](data/episodes/s22e07.json) | Combien pour cet oiseau dans la vitrine ?, Canal+, 2011-12-22 at 12:21:21, first broadcast | [4616903.001](https://catalogue.ina.fr/doc/TV-RADIO/TV_4616903.001/combien-pour-cet-oiseau-dans-la-vitrine) |
| [s25e15](data/episodes/s25e15.json) | La guerre de l'art, W9, 2018-03-31 at 20:15:23, marked as a repeat. See the [premiere discrepancy](DISCREPANCIES.md#s25e15-france-premiere). | [717106.015](https://catalogue.ina.fr/doc/TV-RADIO/SA_717106.015/la-guerre-de-l-art) |

The TV–Radio searches did not locate a matching notice for
[s33e21](data/episodes/s33e21.json). Its recorded France date refers to Disney+
availability, which requires platform evidence. The
[Satellite & TNT search for 2022-10-05](https://catalogue.ina.fr/docListe/TV-RADIO/?base_label=TVSAT&itoustext=Simpson&datdif=05%2F10%2F2022&sujets_filter=0&nbLignes=50&bool_operator=AND)
returned other episodes.

#### Catalogue-wide episode audit

`scripts/audit_ina.py` searches both TV collections for `Simpson` by broadcast
date, splitting any window that exceeds the catalogue's 500-row limit. It keeps
episode notices from the series collection and matches normalized France French
or English titles, including bilingual notice titles. Duplicate or conflicting
title matches and notices that appear to predate the original English release
stay unassigned. This is a title-based audit. Generic collection listings,
unrecognized title variants, and records outside the public results still need
episode-level research.

```sh
python3 scripts/audit_ina.py --end 2026-12-12 --cache dist/ina-cache \
  --output dist/ina-audit --verify-status
```

`episodes.csv` compares the earliest matched television airing with the API's
recorded France television date, when available. It includes Disney+ dates for
reference and keeps the original INA dates alongside civil dates in
`broadcasts.csv` for slots past midnight. `broadcasts.csv` preserves direct
notice URLs for repeats, same-day airings, and unresolved title matches.
`--verify-status` reads the labels on same-day and earlier candidate notices
and on the earliest notices for episodes with reviewed matches.
An earlier match or a same-day repeat label merits review. A later airing
alone gives no evidence against the recorded date. The reports are local
research outputs, and the audit does not edit episode records.

The 2026-12-12 run compared 822 episode records and matched 633 to 34,072
broadcast notices. Matched broadcasts ran from
[1995-01-07 on Canal+](https://catalogue.ina.fr/doc/TV-RADIO/TV_2536.001/mon-pote-l-elephant)
through [2022-12-31 on Série Club](https://catalogue.ina.fr/doc/TV-RADIO/SA_1220934.030/noel-mortel).
It found 255 episodes with a first-broadcast label on the recorded date, 210
with a repeat label on that date, 14 with an earlier television airing, and
153 with later airings only. One matched record lacked a France date. The
remaining 189 had no accepted episode match. See the
[date audit entries](DISCREPANCIES.md#inathèque-catalogue-wide-date-audit-checked-2026-12-12)
for the individual conflicts.

#### Fuzzy follow-up for seasons 1–30 (checked 2026-12-12)

The follow-up ranked unmatched catalogue titles by similarity to the French and
English episode titles, searched the recorded broadcast days, and checked
alternate spellings and synopsis terms. Matches were accepted against a
synopsis, bilingual notice, or episode guide and schedule context. Similarity
scores only generated candidates.

The [reviewed match table](scripts/ina_episode_matches.csv) gives the audit
script direct notice references. A title rule applies to the complete
normalized catalogue title. A notice rule applies to a single reviewed
broadcast, which keeps ambiguous titles such as *L'enfer du jeu* and *Kamp
Krusty* from matching every airing under that title. Disputed notices remain
unassigned. See the [variants and date findings](DISCREPANCIES.md#ina-fuzzy-match-follow-up-checked-2026-12-12).

The refreshed audit matched 661 of 822 episode records to 35,512 notices. The
28 newly matched records include 13 with a first-broadcast label on the
recorded France date, seven with a repeat on that date, and eight with later
airings only. One of the original 29 remains unmatched. Searches by alternate
title, Duffman and Duff, and programme code TABF10 did not identify a TV
broadcast for [s26e17](data/episodes/s26e17.json). The
[W9 notices for the 2018-09-22 run](https://catalogue.ina.fr/doc/TV-RADIO/SA_758716.015/police-du-ciel)
go from episode 16 directly to [episode 18](https://catalogue.ina.fr/doc/TV-RADIO/SA_758716.016/maman-bulldozer),
as does the [published schedule](https://tv-programme.com/w9/samedi-22-septembre-2018/).
The recorded 2020-04-07 France release is identified as Disney+ in the
[episode reference](https://fr.wikipedia.org/wiki/Le_Nouveau_Duffman).

### French Wikipedia production code audit

On 2026-11-02, the 17 `production_code_disagreement` entries in the cached
MediaWiki report were compared with the [Simpsons Park episode guide](https://www.simpsonspark.com/guide-des-episodes)
and the [Wikisimpsons episode list](https://simpsonswiki.com/wiki/List_of_episodes).
Both guides identify each episode by title and overall number and agree with
the dataset's production code in every case. The French Wikipedia value is
different for 16 episodes; its code field is empty for `s37e07`. No dataset
production codes were changed. A later sync should recheck these source fields
in case the French Wikipedia articles are corrected.

| Episode | Dataset, Simpsons Park, Wikisimpsons | French Wikipedia infobox |
| --- | --- | --- |
| `s06e03` | `2F33` | `2F23` |
| `s12e17` | `CABF13` | `CABF14` |
| `s14e20` | `EABF15` | `EABF10` |
| `s15e13` | `FABF09` | `FABF08` |
| `s17e18` | `HABF11` | `HABF10` |
| `s19e07` | `JABF17` | `JABF22` |
| `s19e13` | `KABF06` | `KABF07` |
| `s20e15` | `LABF05` | `LABF11` |
| `s21e07` | `LABF19` | `LABF18` |
| `s21e12` | `MABF05` | `MABF03` |
| `s21e21` | `MABF13` | `MABF12` |
| `s23e19` | `PABF12` | `PABF11` |
| `s24e01` | `PABF21` | `PABF22` |
| `s29e19` | `XABF12` | `XABF09` |
| `s35e10` | `35ABF01` | `35ABF05` |
| `sdpe01` (former `s36e10` part) | `35ABF21` | `36ABF21` |
| `s37e07` | `36ABF18` | missing |

### English US air date audit

On 2026-11-02, the 19 `usa_date_disagreement` entries in the MediaWiki report
were checked against the English Wikipedia [seasons 1–20](https://en.wikipedia.org/wiki/List_of_The_Simpsons_episodes_%28seasons_1%E2%80%9320%29)
and [season 21 onward](https://en.wikipedia.org/wiki/List_of_The_Simpsons_episodes_%28season_21%E2%80%93present%29)
lists, the [Wikisimpsons episode list](https://simpsonswiki.com/wiki/List_of_episodes),
and the [Simpsons Archive season guides](https://www.simpsonsarchive.com/episodeguide/).
Simpsons Archive and Wikisimpsons agree with the dataset's US date for all 19.
English Wikipedia also agrees for the 17 standalone entries. It combines the
two-part stories `s31e19`–`s31e20` and `s33e06`–`s33e07` into one row using
the first part's date; Simpsons Archive and Wikisimpsons list the second parts
separately. No English release dates were changed.

| Episode | Dataset and English sources (US) | French Wikipedia infobox (USA) |
| --- | --- | --- |
| `s03e04` | 1991-10-10 | 1991-10-31 |
| `s03e07` | 1991-10-31 | 1991-09-07 |
| `s03e21` | 1992-04-09 | 1992-04-08 |
| `s04e01` | 1992-09-24 | 1992-09-29 |
| `s04e20` | 1993-04-29 | 1993-04-24 |
| `s05e01` | 1993-09-30 | 1993-10-07 |
| `s09e21` | 1998-04-19 | 1998-04-18 |
| `s10e19` | 1999-04-11 | 1999-04-25 |
| `s11e08` | 1999-11-28 | 1999-11-21 |
| `s12e06` | 2000-12-03 | 2000-11-26 |
| `s12e15` | 2001-03-04 | 2001-03-11 |
| `s12e16` | 2001-03-11 | 2001-04-01 |
| `s14e19` | 2003-05-04 | 2003-04-27 |
| `s15e17` | 2004-04-18 | 2004-05-18 |
| `s17e21` | 2006-05-14 | 2006-05-21 |
| `s21e09` | 2010-01-03 | 2010-01-01 |
| `s25e11` | 2014-01-26 | 2014-01-27 |
| `s31e20` | 2020-05-03 | 2020-04-26 (first part) |
| `s33e07` | 2021-11-14 | 2021-11-07 (first part) |

### Québec premiere networks

The maintainer supplied a season-based network mapping on 2026-11-02. Existing
dated `fr-CA` releases were checked against the corresponding broadcast period
before adding `network`:

| Seasons | Network | Applied to current releases |
| --- | --- | --- |
| 1 | Super Écran from 1991-02-15 | 13 undated releases |
| 2–12 | TQS | 256 undated releases |
| 13–35 | Télétoon, September 2004–September 2025 | 343 dated and 156 undated releases |
| 36 onward | Noovo from 2026-09-09 | Eight dated releases in season 36 |

The season 36 change is supported by [Bell Media's 2026 announcement](https://www.bellmedia.ca/fr/salle-de-presse/presse/bell-media-et-disney-annoncent-un-nouvel-accord-pour-la-diffusion-et-le-doublage-des-simpson-au-quebec-2/).
[Corus's autumn 2024 programming announcement](https://assets.corusent.com/wp-content/uploads/2024/08/Communique_Lancement_CorusFr_A24.pdf)
lists season 35 among Télétoon's new programming. The older [French Wikipedia
series history](https://fr.wikipedia.org/wiki/Les_Simpson) describes the
Super Écran, TQS, and Télétoon transitions. A [2004 Télétoon press release](https://www.simpsonspark.com/images/news/teletoon_simpson.pdf)
explicitly announces its season 13 Québec premiere, and [Simpsons Park's
broadcast history](https://www.simpsonspark.com/dossiers/pays) says TQS funded
the dub through season 12. These network values are inferred
from the season and date, rather than from an individual episode listing; an
episode-specific source takes precedence if a later check finds an exception.
Three existing `Télétoon (Canada)` labels were normalized to `Télétoon`.

The maintainer also confirmed on 2026-11-02 that every main-series episode
before season 36 had a Québec French dub. For 427 episodes in seasons 1–35
without a dated Québec release, an undated `{"language": "fr-CA", "country":
"CA"}` entry records that fact. Its `network` now follows the season mapping
above, while its premiere date remains unknown. Existing dated Québec entries
and their networks were preserved. The undated entries can be completed when
episode-level premiere evidence is found.

#### CRTC Télétoon French program logs (checked 2026-12-12)

The [CRTC Open Government television program logs](https://open.canada.ca/data/en/dataset/800106c1-0b08-401e-8be2-ac45d62e662e)
were downloaded to `../../data/crtc-television-logs/`. The reference table maps
the French Télétoon feed `TLTOON` to legacy `LogServiceID` 3702. The local
`derived/teletoon_fr_program_rows.csv` retains source paths, row numbers, program
classes, dates, times, and subtitles. `derived/teletoon_fr_airings.csv` groups
the program segments into logged airings. Legacy `LogEntryDate`, rather than
the monthly batch `LogDate`, gives the broadcast day. In STAR2 files, `PGR`
identifies a program and `PFS`/`SEG` identify its segments; promotions are
excluded. A log's first observed airing is not necessarily an episode's
premiere, especially before the archive's September 2014 starting point.

Two missing `fr-CA` dates were added from title-identified, full program rows:

| Record | Date and time on TLTOON | Source entry |
| --- | --- | --- |
| [`s35e06`](data/episodes/s35e06.json) | 2024-11-14, 21:00, `Espions en herbe` | [2024-11 ZIP](https://applications.crtc.gc.ca/OpenData/Television%20Logs/STAR2/2024/2024-11.zip), `2024-11/TLTOON_202411_19143039.log`, row 15457 |
| [`s35e10`](data/episodes/s35e10.json) | 2024-12-05, 21:00, `Triche, mais triche égal` | [2024-12 ZIP](https://applications.crtc.gc.ca/OpenData/Television%20Logs/STAR2/2024/2024-12.zip), `2024-12/TLTOON_202412_165926862.log`, row 5058 |

The CRTC's episode-number labels do not consistently equal this API's aired-order
`overall_number`. For example, `EPS# 597` is logged on 2016-09-08, the known
Québec date for `s27e01` (overall 575), before `s28e01` (overall 597) was
released in the US. Do not use numeric-only matches to change episode dates.
See [DISCREPANCIES.md](DISCREPANCIES.md) for title-identified and numeric-only
date conflicts left open for review.

### US premiere networks

The maintainer confirmed that numbered episodes premiered on FOX in the US.
The [FOX series page](https://www.fox.com/the-simpsons/)
identifies the broadcaster, while the [Disney+ exclusive episode
list](https://simpsonswiki.com/wiki/Disney%2B_exclusive_episodes) identifies the
six exclusive records by eight production codes: `35ABF19`–`35ABF22` and
`36ABF19`–`36ABF22`. These are `sdpe01`–`sdpe06`, including two two-part
releases. Their `en` US release entries have `network: "Disney+"`;
the 810 numbered episodes with dated US entries have `network: "FOX"`. The 22
English entries whose country was still omitted were identified as US
premieres from this episode classification. The separate GB/Sky1 release in
`s20e14` remains alongside its later US/FOX release.
The [Wikisimpsons broadcast-order list](https://simpsonswiki.com/wiki/List_of_episodes)
was cross-checked on 2026-11-02: its Disney+ sections correspond to the same
eight production-coded parts. The four later season 38 broadcasts noted in the
November 2026 review are now included in the season 38 records; none is marked
as a Disney+ premiere.

The [season 32 episode list](https://fr.wikipedia.org/wiki/Saison_32_des_Simpson)
also records a Canadian broadcast of `s32e04` on 2020-10-18 before its US
broadcast on 2020-11-01. The maintainer identified Citytv as the Canadian
network; a [contemporaneous episode reminder](https://tstoaddicts.com/2020/10/31/episode-reminder-treehouse-of-horror-xxxi-season-32-episode-4-2/)
independently notes the earlier Citytv airing. Its existing French releases
remain in the dataset, and the API's derived `original_air_date` is now
2020-10-18.

## Film articles

The 2007 film's [French article](https://fr.wikipedia.org/wiki/Les_Simpson%2C_le_film)
lists “Les Simpson, le film” as both the French and Québec title. As checked on
2026-11-01, the [2027 film's English article](https://en.wikipedia.org/wiki/The_New_Simpsons_Movie)
has no French Wikipedia language link, and no established French or Québec title
was found. Its `links.wikipedia_fr` is `null`; its regional titles remain omitted.
Recheck both when the film receives a localized title or French article.

## Short film sources

Checked on 2026-11-01. The Tracey Ullman dataset contains 48 shorts. [The Simpsons shorts, revision
1377993342](https://en.wikipedia.org/w/index.php?title=The_Simpsons_shorts&oldid=1377993342)
supplies the aired titles and dates; [Wikisimpsons production order, revision
1487273](https://simpsonswiki.com/w/index.php?title=List_of_episodes_by_production_order&oldid=1487273)
supplies the `MG01`–`MG48` production codes and individual Wikisimpsons links.
Wikipedia and Wikisimpsons disagree on the dates of `MG09`, `MG16`, `MG17`,
`MG28`, and `MG29`; these records use the dates on the Wikipedia shorts list.
The parenthesized `4W`/`5W` codes on Wikisimpsons belong to *The Tracey Ullman
Show* episodes and are not used as the shorts' production codes.
The two lists also use different English names for `MG10`, `MG15`, `MG19`, and
`MG40`; the records use the titles on the Wikipedia shorts list.

The Disney+ dataset contains the [nine shorts listed on Wikipedia, revision
1374017134](https://en.wikipedia.org/w/index.php?title=The_Simpsons_Disney%2B_shorts&oldid=1374017134),
plus four *Simpsons × Fortnite* shorts released on Disney+ in 2025:
[Apocalypse D'oh!](https://simpsonswiki.com/wiki/Apocalypse_D%27oh%21),
[Sugar High](https://simpsonswiki.com/wiki/Sugar_High),
[Multiplidiocy](https://simpsonswiki.com/wiki/Multiplidiocy), and
[The Incredible Bulk](https://simpsonswiki.com/wiki/The_Incredible_Bulk).
The dataset also includes three earlier shorts now available on Disney+:
[The Longest Daycare](https://en.wikipedia.org/wiki/The_Longest_Daycare),
[Playdate with Destiny](https://en.wikipedia.org/wiki/Playdate_with_Destiny), and
[Te Deseo Lo Mejor](https://en.wikipedia.org/wiki/Te_Deseo_Lo_Mejor).
Their dated release entries record their first public release, including theatrical
premieres for the two Maggie shorts. The Disney+ list does not provide production
codes for its nine films, and no verified codes were found for the other seven
shorts. All 16 use stable lowercase title slugs; `production_code` is omitted.
Full-length Disney+ exclusive episodes are in `data/disney-plus-episodes/`.

### French titles of Disney+ shorts (reviewed 2026-12-07)

The signed-in `fr-CA` and `fr-FR` Disney+ profiles displayed different titles
for five shorts. Their canonical `titles` now retain separate regional values;
the `streaming.disney_plus.titles` fields preserve the catalog text verbatim.
For Maggie shorts, the canonical French typography follows the maintainer's
`Maggie Simpson dans « … »` format, including when a Disney+ page omits the
series prefix or guillemets.

| Record | Canadian source | France source |
| --- | --- | --- |
| `playdate-with-destiny` | [Disney+ fr-CA](https://www.disneyplus.com/fr-ca/browse/entity-6ea838b5-b5ac-45e0-8980-881d906a91a0) | [Disney+ fr-FR](https://www.disneyplus.com/fr-fr/browse/entity-6ea838b5-b5ac-45e0-8980-881d906a91a0) |
| `rogue-not-quite-one` | [Disney+ fr-CA](https://www.disneyplus.com/fr-ca/browse/entity-13c6353b-7794-420c-9a84-831b4943d271) | [Disney+ fr-FR](https://www.disneyplus.com/fr-fr/browse/entity-13c6353b-7794-420c-9a84-831b4943d271) |
| `the-longest-daycare` | [Québec film classification](https://repertoire.cinema.mcc.gouv.qc.ca/film/maggie-simpson-dans-le-jour-de-garderie-le-plus-long-368927/) | [Disney+ fr-FR](https://www.disneyplus.com/fr-fr/browse/entity-066a121a-a89a-44a8-9f2d-56b21f0c7241) |
| `the-simpsons-meet-the-bocellis-in-feliz-navidad` | [Disney+ fr-CA](https://www.disneyplus.com/fr-ca/browse/entity-1dcf7fc2-0989-44eb-992c-938c07a1c26f) | [Disney+ fr-FR](https://www.disneyplus.com/fr-fr/browse/entity-1dcf7fc2-0989-44eb-992c-938c07a1c26f) |
| `when-billie-met-lisa` | [Disney+ fr-CA](https://www.disneyplus.com/fr-ca/browse/entity-ea439976-b9b0-4ac6-b79f-77c7b1a709da) | [Disney+ fr-FR](https://www.disneyplus.com/fr-fr/browse/entity-ea439976-b9b0-4ac6-b79f-77c7b1a709da) |

The Canadian Disney+ page for `the-longest-daycare` currently displays its
English title; the Québec classification record supplies its French Canadian
theatrical title. See [DISCREPANCIES.md](DISCREPANCIES.md) for that distinction.

[The Simpsons Yule Log](https://simpsonswiki.com/wiki/The_Simpsons_Yule_Log)
is an hour-long Disney+ special, so it is in `data/specials/`, keyed by a title
slug without a production code. Its December 22, 2025 release date comes from
that article. The repository owner supplied its French-language display title
and Disney+ content ID along with those of 12 shorts on November 1, 2026; see
[DISNEY_PLUS_IDS.md](DISNEY_PLUS_IDS.md).

## France French title and release audit (2026-12-12)

The audit covered 816 numbered episodes and six full-length Disney+
exclusives. The title comparison used the saved
[French Wikipedia list revision](https://fr.wikipedia.org/w/index.php?oldid=240864494),
Simpsons Park's individual pages, the saved INAthèque notices, and the
`streaming.disney_plus.titles.fr-FR` observations already stored on the records.
It used the overall episode number for the Wikipedia list and the verified
episode links for Simpsons Park. The Disney+ observations are catalog
snapshots and supply no France premiere dates.

French Wikipedia date evidence comes from the cached episode infobox revisions.
Simpsons Park exposes France television and Disney+ under separate flags on
its episode pages. All 798 linked pages were fetched, including the two pages
for the first Disney+ exclusive. The existing INA audit matched notices by
title and supplies the civil broadcast date, channel, notice URL, and
first-broadcast or repeat status where available. A title match is an identity
lead for individual notice review.

The local comparison is in `dist/fr-fr-audit/episodes.csv`, with weekday
counts, date ranges, and reversal counts in `dist/fr-fr-audit/cadence.csv`.
Open findings, thresholds, and source links are in the
[France French episode audit](DISCREPANCIES.md#france-french-episode-audit-checked-2026-12-12).

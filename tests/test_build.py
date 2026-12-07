import importlib.util
import json
from pathlib import Path
import re
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("simpsons_build", ROOT / "scripts" / "build.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class BuildTests(unittest.TestCase):
    def test_guide_title_fallbacks(self):
        titles = {"en": "English", "fr": "French", "fr-FR": "France", "fr-CA": "Québec"}
        self.assertEqual(module.guide_title(titles, "en"), "English")
        self.assertEqual(module.guide_title(titles, "fr-FR"), "France")
        self.assertEqual(module.guide_title(titles, "fr-CA"), "Québec")
        self.assertEqual(module.guide_title({"en": "English", "fr-FR": "France"}, "fr-CA"), "France")
        self.assertEqual(module.guide_title({"en": "English", "fr": "French"}, "fr-CA"), "French")
        self.assertEqual(module.guide_title({"en": "English"}, "fr-CA"), "English")

    def test_guide_uses_first_english_release_and_shows_all_releases(self):
        record = {
            "id": "s20e14", "titles": {"en": "Episode"}, "original_air_date": "2009-03-10",
            "releases": [
                {"language": "en", "date": "2009-03-22", "country": "US", "network": "FOX"},
                {"language": "fr-FR", "date": "2009-03-10", "country": "FR", "network": "Canal+"},
                {"language": "en", "date": "2009-03-17", "country": "GB", "network": "Sky1"},
                {"language": "fr-CA", "country": "CA", "network": "TQS <test>",
                 "network_episode_number": 12},
            ],
        }
        self.assertEqual(module.first_english_date(record), "2009-03-17")
        guide = module.render_episode_guide({"seasons": {"s20": {"id": "s20"}},
                                              "episodes": {"s20e14": record}})
        self.assertRegex(guide, r'id="s20e14"[^\n]*<time datetime="2009-03-17">')
        self.assertIn('data-i18n="premiereDate">Premiere date', guide)
        self.assertIn('id="s20e14-releases" data-i18n="releases">Releases', guide)
        self.assertEqual(guide.count('<span class="release-premiere"'), 1)
        self.assertLess(guide.index('datetime="2009-03-10"'), guide.index('datetime="2009-03-17"',
                                                                            guide.index('id="s20e14-releases"')))
        self.assertIn('data-i18n="releaseDateUnknown">Date not recorded', guide)
        self.assertIn('TQS &lt;test&gt;', guide)
        self.assertIn('data-i18n="networkEpisodeNumber" data-number="12">Network-listed episode no. 12', guide)
        self.assertNotIn('TQS <test>', guide)

    def test_guide_summary_availability_matches_french_region_and_release_type(self):
        guide = module.render_episode_guide({
            "seasons": {"s01": {"id": "s01"}},
            "episodes": {"s01e01": {
                "id": "s01e01", "titles": {"en": "Episode"},
                "releases": [{"language": "fr-FR", "country": "FR"}],
                "streaming": {"disney_plus": {
                    "audio_languages": ["fr-CA"], "subtitle_languages": ["fr-FR"]}},
            }},
            "disney-plus-episodes": {"sdpe01": {
                "id": "sdpe01", "titles": {"en": "Exclusive"},
                "releases": [{"language": "fr-FR", "network": "Disney+"}],
            }},
            "movies": {"movie-2007": {
                "id": "movie-2007", "titles": {"en": "Movie"},
                "releases": [{"language": "fr-CA", "network": "Theatrical"}],
            }},
        })
        episode_row = guide.split('id="s01e01"', 1)[1].split('</tr>', 1)[0]
        self.assertIn('</button></th><td class="availability-column">', episode_row)
        self.assertIn('class="availability-dot" data-availability-locale="fr-FR" hidden>'
                      '<span class="sr-only" data-i18n="broadcastFrenchFrance">', episode_row)
        self.assertIn('class="availability-dot disney-audio" data-availability-locale="fr-CA" hidden>'
                      '<span class="sr-only" data-i18n="disneyAudioFrenchQuebec">', episode_row)
        self.assertNotIn('disneyAudioFrenchFrance', episode_row)
        self.assertIn('class="availability-legend" data-i18n-aria="availabilityLegend"', guide)
        self.assertIn('<th scope="col" class="availability-column"><span class="sr-only" '
                      'data-i18n="availability">Availability</span></th>', guide)
        self.assertIn('id="s01e01-details" hidden><td colspan="7">', guide)
        self.assertIn('id="sdpe01-details" hidden><td colspan="5">', guide)
        exclusive_row = guide.split('id="sdpe01"', 1)[1].split('</tr>', 1)[0]
        movie_row = guide.split('id="movie-2007"', 1)[1].split('</tr>', 1)[0]
        self.assertNotIn('availability-dots', exclusive_row)
        self.assertNotIn('availability-dots', movie_row)

    def test_episode_guide_escapes_metadata_and_links_only_known_ids(self):
        guide = module.render_episode_guide({
            "seasons": {"s01": {"id": "s01"}},
            "episodes": {"s01e01": {
                "id": "s01e01", "titles": {"en": "<script>alert(1)</script>"},
                "links": {"wikipedia": None},
                "streaming": {"disney_plus": {"content_id": "id?part"}},
            }},
            "movies": {"movie-2027": {
                "id": "movie-2027", "titles": {"en": "Film & <script>"},
                "planned_release_date": "2027-09-03",
            }},
        })
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", guide)
        self.assertNotIn("<script>alert(1)</script>", guide)
        self.assertIn("No standalone English Wikipedia article", guide)
        self.assertIn("https://www.disneyplus.com/play/id%3Fpart", guide)
        self.assertIn("Film &amp; &lt;script&gt;", guide)
        self.assertNotIn("Film & <script>", guide)
        self.assertIn('<div data-english-title hidden><dt data-i18n="englishTitle">English title</dt>'
                      '<dd>&lt;script&gt;alert(1)&lt;/script&gt;</dd></div>', guide)
        self.assertIn('id="movie-2027-details" hidden', guide)
        self.assertIn('September 3, 2027</time> <span class="date-note" data-i18n="planned">(planned)</span>', guide)

    def test_build_outputs_expected_maps(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "dist" / "v1"
            count = module.build(ROOT / "data", out)
            self.assertGreaterEqual(count, 2)
            self.assertTrue((out.parent / "index.html").is_file())
            self.assertTrue((out.parent / "docs" / "index.html").is_file())
            self.assertTrue((out.parent / "site-i18n.js").is_file())
            self.assertIn('href="/docs/"', (out.parent / "index.html").read_text(encoding="utf-8"))
            landing = (out.parent / "index.html").read_text(encoding="utf-8")
            self.assertIn('id="language-select"', landing)
            self.assertIn('src="site-i18n.js"', landing)
            self.assertIn('id="sample-title" data-title-en="Simpsons Roasting on an Open Fire" '
                          'data-title-fr-fr="Noël mortel" data-title-fr-ca="Homer au nez rouge"', landing)
            guide = (out.parent / "episodes" / "index.html").read_text(encoding="utf-8")
            self.assertIn('id="language-select"', guide)
            self.assertIn('src="../site-i18n.js"', guide)
            self.assertIn('data-title-fr-fr="Noël mortel" data-title-fr-ca="Homer au nez rouge"', guide)
            self.assertRegex(guide, r'id="s13e14"[^\n]*data-title-fr-fr="To Bart or not to Bart"'
                                    r' data-title-fr-ca="Contes du domaine public"')
            i18n = (out.parent / "site-i18n.js").read_text(encoding="utf-8")
            french_keys = set(re.findall(r'^\s+([A-Za-z][A-Za-z0-9]*):',
                                         i18n.split("const french = {", 1)[1].split("\n  };", 1)[0], re.M))
            used_keys = set(re.findall(r'data-i18n(?:-html|-aria)?="([A-Za-z][A-Za-z0-9]*)"',
                                       landing + guide))
            self.assertFalse(used_keys - french_keys)
            self.assertIn('href="/episodes/"', (out.parent / "index.html").read_text(encoding="utf-8"))
            self.assertEqual(guide.count('<tr class="episode-row"'),
                             len(json.loads((out / "episodes.json").read_text(encoding="utf-8"))))
            self.assertEqual(guide.count('<tr class="episode-row media-row"'), 72)
            ids = re.findall(r'\bid="([^"]+)"', guide)
            controls = re.findall(r'\baria-controls="([^"]+)"', guide)
            self.assertEqual(len(ids), len(set(ids)))
            self.assertEqual(len(controls), guide.count('<tr class="episode-row'))
            self.assertTrue(set(controls).issubset(ids))
            self.assertIn('id="classic"', guide)
            self.assertIn('id="modern"', guide)
            self.assertIn('id="disney-plus-episodes"', guide)
            self.assertIn('id="sdpe01-details" hidden', guide)
            self.assertIn('id="movies"', guide)
            self.assertIn('id="tracey-ullman-shorts"', guide)
            self.assertIn('id="disney-plus-shorts"', guide)
            self.assertIn('id="movie-2007-details" hidden', guide)
            self.assertIn('id="MG01-details" hidden', guide)
            self.assertIn('<dt>TVDB</dt><dd><code>4350173</code></dd>', guide)
            self.assertIn('href="https://thetvdb.com/series/the-simpsons/episodes/4350173"', guide)
            self.assertIn('href="https://thetvdb.com/series/the-simpsons/episodes/355231"', guide)
            self.assertIn('href="https://thetvdb.com/movies/the-simpsons-movie"', guide)
            self.assertIn('TVDB Movie ↗', guide)
            self.assertIn('href="https://thetvdb.com/series/the-simpsons/seasons/official/1"', guide)
            self.assertIn('href="https://thetvdb.com/series/the-simpsons/seasons/official/38"', guide)
            self.assertIn('href="https://thetvdb.com/series/the-simpsons/episodes/10854225"', guide)
            self.assertIn('href="https://thetvdb.com/series/the-simpsons/episodes/10854224"', guide)
            self.assertIn('TVDB ↗', guide)
            tvdb_index = json.loads((out / "tvdb.json").read_text(encoding="utf-8"))
            self.assertEqual(tvdb_index["4350173"],
                             {"dataset": "shorts/tracey-ullman", "id": "MG01"})
            self.assertEqual(tvdb_index["355231"], {"dataset": "movies", "id": "movie-2007"})
            movie = json.loads((out / "movies.json").read_text(encoding="utf-8"))["movie-2007"]
            self.assertEqual(movie["tvdb"], "355231")
            self.assertEqual(movie["links"]["tvdb_movie"],
                             "https://thetvdb.com/movies/the-simpsons-movie")
            self.assertIn({"language": "en", "date": "2007-07-27", "country": "US",
                           "network": "Theatrical"}, movie["releases"])
            self.assertIn({"language": "en", "date": "2007-07-21", "country": "US",
                           "network": "Premiere"}, movie["releases"])
            self.assertEqual(module.first_english_date(movie), "2007-07-21")
            self.assertIn({"language": "fr-FR", "date": "2007-07-25", "country": "FR",
                           "network": "Theatrical"}, movie["releases"])
            self.assertEqual(tvdb_index["2727"], {"dataset": "seasons", "id": "s01"})
            self.assertEqual(tvdb_index["10854225"], {"dataset": "episodes", "id": "s36e10"})
            self.assertEqual(tvdb_index["10854224"], {"dataset": "disney-plus-episodes", "id": "sdpe01"})
            self.assertEqual(tvdb_index["11849270"], {"dataset": "disney-plus-episodes", "id": "sdpe04"})
            for dataset, filename in module.DATASETS.items():
                dataset_records = json.loads((out / filename).read_text(encoding="utf-8"))
                for record in dataset_records.values():
                    if record.get("tvdb"):
                        self.assertNotIn("tvdb", record.get("links", {}), (dataset, record["id"]))
            disney_episodes = json.loads((out / "disney-plus-episodes.json").read_text(encoding="utf-8"))
            self.assertEqual(set(disney_episodes), {f"sdpe{number:02}" for number in range(1, 7)})
            self.assertEqual(disney_episodes["sdpe01"]["tvdb"], "10854224")
            self.assertEqual(disney_episodes["sdpe01"]["production_codes"], ["35ABF21", "35ABF22"])
            self.assertEqual(disney_episodes["sdpe01"]["overall_numbers"], [778, 779])
            self.assertEqual(disney_episodes["sdpe04"]["production_codes"], ["36ABF20", "36ABF21"])
            self.assertEqual(disney_episodes["sdpe04"]["overall_numbers"], [806, 807])
            self.assertIn('href="https://thetvdb.com/series/the-simpsons/episodes/10854224"', guide)
            self.assertIn('id="the-longest-daycare-details" hidden', guide)
            self.assertIn('DVD on Amazon', guide)
            self.assertIn('https://www.disneyplus.com/play/066a121a-a89a-44a8-9f2d-56b21f0c7241', guide)
            self.assertIn('id="season-38"', guide)
            self.assertIn('French article', guide)
            self.assertIn('id="s01e01-details" hidden', guide)
            self.assertIn('<dt data-i18n="aspectRatio">Original aspect ratio</dt><dd>4:3</dd>', guide)
            self.assertIn('<dt data-i18n="aspectRatio">Original aspect ratio</dt><dd>16:9</dd>', guide)
            self.assertIn('https://www.disneyplus.com/play/ffb14e5a-38db-4522-a559-3cfa52bcf4df', guide)
            self.assertNotIn('href="https://www.disneyplus.com/play/not-ported-over"', guide)
            self.assertIn('Wikipedia (French)', guide)
            self.assertIn('Simpsons Archive', guide)
            episodes = json.loads((out / "episodes.json").read_text(encoding="utf-8"))
            for record in episodes.values():
                release_dates = [release["date"] for release in record.get("releases", [])
                                 if "date" in release]
                if release_dates:
                    self.assertEqual(record["original_air_date"], min(release_dates), record["id"])
                else:
                    self.assertNotIn("original_air_date", record, record["id"])
            self.assertTrue(all(any(release["language"] == "fr-CA" and release.get("country") == "CA"
                                    for release in record["releases"])
                                for record in episodes.values() if int(record["id"][1:3]) < 36))
            self.assertIn({"language": "fr-CA", "country": "CA", "network": "Super Écran"},
                          episodes["s01e01"]["releases"])
            self.assertIn({"language": "fr-CA", "country": "CA", "network": "TQS"},
                          episodes["s09e01"]["releases"])
            self.assertIn({"language": "fr-CA", "country": "CA", "network": "Télétoon"},
                          episodes["s13e01"]["releases"])
            for episode in episodes.values():
                if not episode.get("releases"):
                    continue
                us_releases = [item for item in episode["releases"]
                               if item["language"] == "en" and item.get("country") == "US"]
                self.assertEqual(len(us_releases), 1, episode["id"])
                self.assertEqual(us_releases[0]["network"], "FOX")
            self.assertTrue(all(any(release.get("network") == "Disney+" and release.get("country") == "US"
                                    for release in record["releases"]) for record in disney_episodes.values()))
            overall_numbers = [record["overall_number"] for record in episodes.values()
                               if "overall_number" in record]
            for record in disney_episodes.values():
                overall_numbers.extend(record.get("overall_numbers", [record["overall_number"]]
                                                  if "overall_number" in record else []))
            self.assertEqual(sorted(overall_numbers), list(range(1, max(overall_numbers) + 1)))
            self.assertEqual(episodes["s20e14"]["releases"][:2], [
                {"language": "en", "date": "2009-03-17", "country": "GB", "network": "Sky1"},
                {"language": "en", "date": "2009-03-22", "country": "US", "network": "FOX"},
            ])
            self.assertEqual(episodes["s32e04"]["original_air_date"], "2020-10-18")
            self.assertIn({"language": "en", "date": "2020-10-18", "country": "CA",
                           "network": "Citytv"}, episodes["s32e04"]["releases"])
            self.assertTrue(any(item["language"] == "fr-FR" and item["country"] == "FR"
                                for item in episodes["s20e14"]["releases"]))
            self.assertIn({"language": "fr-CA", "date": "2015-11-26", "country": "CA",
                           "network": "Télétoon"}, episodes["s26e13"]["releases"])
            self.assertIn({"language": "fr-CA", "date": "2026-11-25", "country": "CA",
                           "network": "Noovo", "network_episode_number": 12},
                          episodes["s36e12"]["releases"])
            noovo_releases = [
                release
                for ident, record in episodes.items()
                if ident.startswith("s36e")
                for release in record["releases"]
                if release.get("network") == "Noovo"
            ]
            self.assertTrue(noovo_releases)
            network_numbers = [release.get("network_episode_number") for release in noovo_releases]
            self.assertTrue(all(type(number) is int and number > 0 for number in network_numbers))
            self.assertEqual(len(network_numbers), len(set(network_numbers)))
            self.assertEqual(episodes["s20e09"]["original_aspect_ratio"], "4:3")
            self.assertEqual(episodes["s20e10"]["original_aspect_ratio"], "16:9")
            self.assertEqual(sum("original_aspect_ratio" in record for record in episodes.values()), len(episodes))
            self.assertTrue(all(record["original_aspect_ratio"] ==
                                ("4:3" if tuple(map(int, record["id"][1:].split("e"))) <= (20, 9) else "16:9")
                                for record in episodes.values()))
            french_wikipedia_links = [record["links"]["wikipedia_fr"]
                                      for record in episodes.values()
                                      if "wikipedia_fr" in record.get("links", {})]
            self.assertTrue(french_wikipedia_links)
            self.assertTrue(all(url.startswith("https://fr.wikipedia.org/wiki/")
                                for url in french_wikipedia_links))
            self.assertTrue(all("\ufffd" not in title for record in episodes.values()
                                for title in record["titles"].values()))
            self.assertEqual(episodes["s37e07"]["titles"]["fr-FR"], "L'Empire Quimby")
            archive_links = {key: record["links"]["simpsons_archive"] for key, record in episodes.items()
                             if "simpsons_archive" in record.get("links", {})}
            self.assertEqual(len(archive_links), 280)
            self.assertEqual(archive_links["s01e01"],
                             "https://www.simpsonsarchive.com/episodes/7G08.html")
            self.assertEqual(archive_links["s07e22"],
                             "https://www.simpsonsarchive.com/episodes/3F19.html")
            self.assertEqual(archive_links["s13e11"],
                             "https://www.simpsonsarchive.com/episodes/DABF06.txt")
            self.assertNotIn("s13e12", archive_links)
            self.assertNotIn("s14e01", archive_links)
            exclusive_ids = {
                "sdpe01": "ed114092-e308-46da-8a7c-04272cce1e45",
                "sdpe02": "c27f4ec6-3cf9-485c-9b40-9f0d0fba639d",
                "sdpe03": "7624fc2b-178e-460c-ab85-9af4ced2e510",
                "sdpe04": "1173a9d5-2521-4f37-b6a1-cddbd20fb393",
                "sdpe05": "bc7b17f1-bf0b-46f8-8654-d67354c6c268",
                "sdpe06": "5acb669f-c090-4b00-8dfd-36710909ee1d",
            }
            for episode_id, content_id in exclusive_ids.items():
                self.assertEqual(disney_episodes[episode_id]["streaming"]["disney_plus"]["content_id"], content_id)
                self.assertIn("fr-FR", disney_episodes[episode_id]["titles"])
                self.assertTrue(any(release["language"] == "fr-FR"
                                    for release in disney_episodes[episode_id]["releases"]))
            self.assertEqual(disney_episodes["sdpe01"]["titles"]["fr-FR"], "Un Noël sous hypnose")
            self.assertEqual(disney_episodes["sdpe04"]["titles"]["fr-FR"],
                             "Les Simpson : Extreme Makeover : Homer Edition")
            self.assertEqual(disney_episodes["sdpe06"]["overall_number"], 809)
            self.assertIn("https://www.disneyplus.com/play/1173a9d5-2521-4f37-b6a1-cddbd20fb393", guide)
            self.assertEqual(episodes["s36e01"]["titles"]["fr-CA"], "La fête de Bart")
            api_spec = json.loads((out.parent / "openapi.json").read_text(encoding="utf-8"))
            self.assertEqual(api_spec["openapi"], "3.0.3")
            self.assertIn("/v1/episodes.json", api_spec["paths"])
            self.assertIn("/v1/disney-plus-episodes.json", api_spec["paths"])
            self.assertIn("/v1/shorts/disney-plus.json", api_spec["paths"])
            self.assertIn("/v1/movies.json", api_spec["paths"])
            production = json.loads((out / "production.json").read_text(encoding="utf-8"))
            self.assertEqual(production["7G08"], {"dataset": "episodes", "id": "s01e01"})
            self.assertEqual(production["MG01"], {"dataset": "shorts/tracey-ullman", "id": "MG01"})
            self.assertEqual(production["MG48"], {"dataset": "shorts/tracey-ullman", "id": "MG48"})
            self.assertEqual(production["35ABF22"], {"dataset": "disney-plus-episodes", "id": "sdpe01"})
            self.assertEqual(production["36ABF21"], {"dataset": "disney-plus-episodes", "id": "sdpe04"})
            self.assertEqual(production["RABF13"], {"dataset": "episodes", "id": "s24e19"})
            self.assertEqual(production["RABF12"], {"dataset": "episodes", "id": "s24e20"})
            self.assertEqual(production["Movie1"], {"dataset": "movies", "id": "movie-2007"})
            ullman = json.loads((out / "shorts" / "tracey-ullman.json").read_text(encoding="utf-8"))
            self.assertEqual(set(ullman), {f"MG{number:02}" for number in range(1, 49)})
            fox_dates = {
                "MG09": "1987-09-27",
                "MG16": "1987-12-13",
                "MG17": "1987-12-20",
                "MG28": "1988-05-08",
                "MG29": "1988-05-01",
            }
            for record_id, record in ullman.items():
                if record_id in fox_dates:
                    date = fox_dates[record_id]
                    self.assertEqual(record["original_air_date"], date)
                    self.assertEqual(record["releases"], [
                        {"language": "en-US", "date": date},
                    ])
                else:
                    self.assertEqual(record["releases"],
                                     [{"language": "en", "date": record["original_air_date"]}])
            self.assertEqual(ullman["MG40"]["titles"]["en"], "Simpson Xmas")
            self.assertTrue(all(record["links"]["simpsonswiki"].startswith("https://simpsonswiki.com/wiki/")
                                for record in ullman.values()))
            disney_shorts = json.loads((out / "shorts" / "disney-plus.json").read_text(encoding="utf-8"))
            self.assertEqual(len(disney_shorts), 16)
            fr_ca_dubs = {"plusaversary", "welcome-to-the-club", "the-force-awakens-from-its-nap",
                          "the-good-the-bart-and-the-loki"}
            disney_en = {"rogue-not-quite-one", "the-most-wonderful-time-of-the-year",
                         "may-the-12th-be-with-you", "plusaversary", "te-deseo-lo-mejor",
                         "the-force-awakens-from-its-nap", "the-good-the-bart-and-the-loki",
                         "when-billie-met-lisa", "the-simpsons-meet-the-bocellis-in-feliz-navidad",
                         "welcome-to-the-club"}
            theatrical_en = {"the-longest-daycare", "playdate-with-destiny"}
            self.assertTrue(all(record["releases"] ==
                                [{"language": "en", "date": record["original_air_date"],
                                  **({"network": "Disney+"} if ident in disney_en else {}),
                                  **({"network": "Theatrical"} if ident in theatrical_en else {})}] +
                                ([{"language": "en", "date": "2020-04-10", "network": "Disney+"}]
                                 if ident == "playdate-with-destiny" else []) +
                                ([{"language": "en", "date": "2020-05-29", "network": "Disney+"}]
                                 if ident == "the-longest-daycare" else []) +
                                ([{"language": "fr-CA", "network": "Disney+"},
                                  {"language": "fr-FR", "network": "Disney+"}] if ident in fr_ca_dubs else [])
                                for ident, record in disney_shorts.items()))
            self.assertEqual(disney_shorts["the-force-awakens-from-its-nap"]["original_air_date"],
                             "2021-05-04")
            self.assertEqual(disney_shorts["apocalypse-doh"]["original_air_date"], "2025-11-01")
            supplied_short_ids = {
                "the-most-wonderful-time-of-the-year": "3839790c-c962-4d61-a5f8-ba2350a83f47",
                "may-the-12th-be-with-you": "28a4c172-5dda-460f-a7e0-98d29c5b3d7f",
                "rogue-not-quite-one": "13c6353b-7794-420c-9a84-831b4943d271",
                "the-simpsons-meet-the-bocellis-in-feliz-navidad": "1dcf7fc2-0989-44eb-992c-938c07a1c26f",
                "welcome-to-the-club": "1d60097d-e7a1-4fe2-8fe1-038f5f46d709",
                "when-billie-met-lisa": "ea439976-b9b0-4ac6-b79f-77c7b1a709da",
                "the-good-the-bart-and-the-loki": "3ffb8049-a23a-4251-b0f6-8a70386919e2",
                "the-force-awakens-from-its-nap": "8ca133cb-d680-45f7-ba51-fc7c92c61db0",
                "the-longest-daycare": "066a121a-a89a-44a8-9f2d-56b21f0c7241",
                "playdate-with-destiny": "6ea838b5-b5ac-45e0-8980-881d906a91a0",
                "plusaversary": "3c791468-6f02-4c33-bbff-ee4b54ef8feb",
                "te-deseo-lo-mejor": "4d935ff3-aa17-4e11-975a-30009a09b359",
            }
            regional_short_ids = {
                "playdate-with-destiny", "rogue-not-quite-one", "the-longest-daycare",
                "the-simpsons-meet-the-bocellis-in-feliz-navidad", "when-billie-met-lisa",
            }
            for short_id, content_id in supplied_short_ids.items():
                self.assertEqual(disney_shorts[short_id]["streaming"]["disney_plus"]["content_id"], content_id)
                french = set(disney_shorts[short_id]["titles"]) - {"en"}
                self.assertEqual(french, {"fr-CA", "fr-FR"} if short_id in regional_short_ids
                                 else {"fr"})
            self.assertEqual(disney_shorts["playdate-with-destiny"]["titles"]["fr-FR"],
                             "Maggie Simpson dans « Rendez-vous avec le destin »")
            for short_id in ("playdate-with-destiny", "rogue-not-quite-one",
                             "the-longest-daycare", "the-force-awakens-from-its-nap"):
                for language, title in disney_shorts[short_id]["titles"].items():
                    if language != "en":
                        self.assertTrue(title.startswith("Maggie Simpson dans « ") and
                                        title.endswith(" »"), (short_id, language, title))
            self.assertTrue(all("production_code" not in record for record in disney_shorts.values()))
            self.assertNotIn("apocalypse-doh", production)
            self.assertEqual(json.loads((out / "commercials.json").read_text(encoding="utf-8")), {})
            seasons = json.loads((out / "seasons.json").read_text(encoding="utf-8"))
            self.assertEqual(len(seasons), 38)
            self.assertEqual(sum("wikipedia_fr" in record.get("links", {}) for record in seasons.values()), 38)
            self.assertEqual(seasons["s05"]["links"]["wikipedia_fr"],
                             "https://fr.wikipedia.org/wiki/Saison_5_des_Simpson")
            self.assertNotIn("movie", seasons)
            self.assertEqual(seasons["s38"]["links"]["wikipedia"],
                             "https://en.wikipedia.org/wiki/The_Simpsons_season_38")
            self.assertEqual([item["format"] for item in seasons["s14"]["amazon_listings"]],
                             ["dvd", "blu_ray"])
            self.assertEqual(seasons["s01"]["amazon_listings"][0]["format"], "dvd")
            self.assertEqual(seasons["s20"]["amazon_listings"][0]["format"], "blu_ray")
            self.assertEqual(seasons["s14"]["amazon_listings"][0]["url"],
                             "https://www.amazon.ca/dp/B005SOH7QS")
            movies = json.loads((out / "movies.json").read_text(encoding="utf-8"))
            self.assertEqual(set(movies), {"movie-2007", "movie-2027"})
            self.assertEqual(movies["movie-2007"]["release_date"], "2007-07-27")
            self.assertEqual(movies["movie-2007"]["production_code"], "Movie1")
            self.assertEqual(movies["movie-2007"]["titles"]["fr-FR"], "Les Simpson, le film")
            self.assertEqual(movies["movie-2007"]["titles"]["fr-CA"], "Les Simpson, le film")
            self.assertEqual(movies["movie-2007"]["links"]["wikipedia_fr"],
                             "https://fr.wikipedia.org/wiki/Les_Simpson,_le_film")
            self.assertEqual(movies["movie-2027"]["planned_release_date"], "2027-09-03")
            self.assertNotIn("production_code", movies["movie-2027"])
            self.assertIsNone(movies["movie-2027"]["links"]["wikipedia_fr"])
            self.assertNotIn("fr-FR", movies["movie-2027"]["titles"])
            specials = json.loads((out / "specials.json").read_text(encoding="utf-8"))
            self.assertEqual(set(specials), {"the-simpsons-yule-log"})
            self.assertEqual(specials["the-simpsons-yule-log"]["streaming"]["disney_plus"]["content_id"],
                             "e04cc982-370f-4b16-96c4-73218b8bb168")
            self.assertEqual(specials["the-simpsons-yule-log"]["titles"]["fr"],
                             "The Simpsons Yule Log")
            self.assertNotIn("the-simpsons-yule-log", production)
            self.assertEqual(json.loads((out / "manifest.json").read_text(encoding="utf-8"))["api_version"], 1)

    def test_build_tvdb_index_from_records(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "data"
            out = Path(temp) / "dist" / "v1"
            for dataset in module.DATASETS:
                (source / dataset).mkdir(parents=True)
            for dataset, ident, tvdb in (
                    ("episodes", "s01e01", "123"),
                    ("episodes", "s01e02", None),
                    ("seasons", "s01", "456"),
                    ("shorts/disney-plus", "sample-short", "789")):
                record = {"id": ident, "titles": {"en": ident}}
                if tvdb is not None:
                    record["tvdb"] = tvdb
                (source / dataset / f"{ident}.json").write_text(json.dumps(record), encoding="utf-8")
            module.build(source, out)
            self.assertEqual(json.loads((out / "tvdb.json").read_text(encoding="utf-8")), {
                "123": {"dataset": "episodes", "id": "s01e01"},
                "456": {"dataset": "seasons", "id": "s01"},
                "789": {"dataset": "shorts/disney-plus", "id": "sample-short"},
            })

    def test_rejects_duplicate_external_ids(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "data"
            for dataset in module.DATASETS:
                (source / dataset).mkdir(parents=True)
            for dataset, ident in (("episodes", "s01e01"), ("seasons", "s01")):
                (source / dataset / f"{ident}.json").write_text(json.dumps({
                    "id": ident, "titles": {"en": ident}, "tvdb": "SAME"
                }), encoding="utf-8")
            with self.assertRaisesRegex(module.ValidationError, "Duplicate tvdb"):
                module.collect(source)

    def test_rejects_missing_non_episode_production(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "MG01.json"
            path.write_text(json.dumps({"id": "MG01", "titles": {"en": "Good Night"}}))
            with self.assertRaisesRegex(module.ValidationError, "production_code"):
                module.parse_record(path, "shorts/tracey-ullman")

    def test_rejects_wrong_original_aspect_ratio(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "s20e10.json"
            record = {"id": "s20e10", "titles": {"en": "Example"},
                      "original_aspect_ratio": "4:3"}
            path.write_text(json.dumps(record), encoding="utf-8")
            with self.assertRaisesRegex(module.ValidationError, "original_aspect_ratio"):
                module.parse_record(path, "episodes")

    def test_disney_short_allows_slug_without_production_code(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sample-short.json"
            path.write_text(json.dumps({"id": "sample-short", "titles": {"en": "Sample Short"},
                                        "releases": [{"language": "en", "date": "2025-11-01"}]}),
                            encoding="utf-8")
            self.assertNotIn("production_code", module.parse_record(path, "shorts/disney-plus"))
            bad = Path(temp) / "SampleShort.json"
            bad.write_text(json.dumps({"id": "SampleShort", "titles": {"en": "Sample"}}),
                           encoding="utf-8")
            with self.assertRaisesRegex(module.ValidationError, "lowercase title slug"):
                module.parse_record(bad, "shorts/disney-plus")

    def test_special_allows_slug_without_production_code(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sample-special.json"
            path.write_text(json.dumps({"id": "sample-special", "titles": {"en": "Sample Special"}}),
                            encoding="utf-8")
            self.assertNotIn("production_code", module.parse_record(path, "specials"))
            bad = Path(temp) / "SampleSpecial.json"
            bad.write_text(json.dumps({"id": "SampleSpecial", "titles": {"en": "Sample"}}),
                           encoding="utf-8")
            with self.assertRaisesRegex(module.ValidationError, "lowercase title slug"):
                module.parse_record(bad, "specials")

    def test_rejects_duplicate_json_keys(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "s01e01.json"
            path.write_text('{"id":"s01e01","id":"s01e01","titles":{"en":"Hello"}}')
            with self.assertRaisesRegex(module.ValidationError, "Duplicate JSON key"):
                module.parse_record(path, "episodes")

    def test_rejects_bad_language_tag(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "s01e01.json"
            path.write_text(json.dumps({"id": "s01e01", "titles": {"fr_CA": "Titre"}}))
            with self.assertRaisesRegex(module.ValidationError, "language tag"):
                module.parse_record(path, "episodes")

    def test_releases_allow_unknown_dates_and_derive_first_air_date(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "s01e01.json"
            record = {"id": "s01e01", "titles": {"en": "Example"}, "releases": [
                {"language": "en", "date": "2009-03-22", "country": "US", "network": "FOX"},
                {"language": "en", "date": "2009-03-17", "country": "GB", "network": "Sky1"},
                {"language": "fr-CA", "country": "CA", "network": "Noovo",
                 "network_episode_number": 12},
            ]}
            path.write_text(json.dumps(record), encoding="utf-8")
            parsed = module.parse_record(path, "episodes")
            self.assertEqual(parsed["original_air_date"], "2009-03-17")
            self.assertNotIn("date", parsed["releases"][2])
            self.assertEqual(parsed["releases"][2]["network_episode_number"], 12)
            for invalid in (
                {"language": "fr-CA", "date": None},
                {"language": "fr_CA"},
                {"language": "en", "date": "2009-02-30"},
                {"language": "en", "country": "UK1"},
                {"language": "en", "network": " "},
                {"language": "fr-CA", "network_episode_number": 0},
                {"language": "fr-CA", "network_episode_number": True},
                {"language": "fr-CA", "network_episode_number": 1.5},
            ):
                with self.subTest(invalid=invalid):
                    record["releases"] = [invalid]
                    path.write_text(json.dumps(record), encoding="utf-8")
                    with self.assertRaises(module.ValidationError):
                        module.parse_record(path, "episodes")
            record["releases"] = [{"language": "en", "date": "2009-03-17"}]
            record["original_air_date"] = "2009-03-22"
            path.write_text(json.dumps(record), encoding="utf-8")
            with self.assertRaisesRegex(module.ValidationError, "derived from releases"):
                module.parse_record(path, "episodes")

    def test_validates_reference_links(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "s01e01.json"
            record = {"id": "s01e01", "titles": {"en": "Example"},
                      "links": {"wikipedia": "https://en.wikipedia.org/wiki/List_of_The_Simpsons_episodes#ep1"}}
            path.write_text(json.dumps(record))
            self.assertEqual(module.parse_record(path, "episodes")["links"], record["links"])
            record["links"] = {"wikipedia": None}
            path.write_text(json.dumps(record))
            self.assertIsNone(module.parse_record(path, "episodes")["links"]["wikipedia"])
            for invalid in (None, {}, {"wikipedia": "http://en.wikipedia.org/wiki/Example"},
                            {"bad name": "https://example.org"},
                            {"wikipedia": "https://user@example.org/page"},
                            {"wikipedia": False}):
                with self.subTest(links=invalid):
                    record["links"] = invalid
                    path.write_text(json.dumps(record))
                    with self.assertRaisesRegex(module.ValidationError, "links|link name"):
                        module.parse_record(path, "episodes")
            record["tvdb"] = "55452"
            record["links"] = {"tvdb": "https://thetvdb.com/series/the-simpsons/episodes/55452"}
            path.write_text(json.dumps(record))
            with self.assertRaisesRegex(module.ValidationError, "redundant"):
                module.parse_record(path, "episodes")

    def test_rejects_affiliate_amazon_listing(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "s14.json"
            path.write_text(json.dumps({
                "id": "s14", "titles": {"en": "Season Fourteen"},
                "amazon_listings": [{"url": "https://www.amazon.ca/dp/B005SOH7QS?tag=affiliate",
                                     "asin": "B005SOH7QS", "format": "dvd"}]
            }))
            with self.assertRaisesRegex(module.ValidationError, "clean HTTPS ASIN link"):
                module.parse_record(path, "seasons")

    def test_movie_without_production_code_and_release_date_validation(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "movie-2027.json"
            record = {"id": "movie-2027", "titles": {"en": "New Movie"},
                      "planned_release_date": "2027-09-03"}
            path.write_text(json.dumps(record))
            self.assertEqual(module.parse_record(path, "movies"), record)
            record["planned_release_date"] = "2027-02-30"
            path.write_text(json.dumps(record))
            with self.assertRaisesRegex(module.ValidationError, "planned_release_date"):
                module.parse_record(path, "movies")
            path = Path(temp) / "new-movie.json"
            record["id"] = "new-movie"
            record["planned_release_date"] = "2027-09-03"
            path.write_text(json.dumps(record))
            with self.assertRaisesRegex(module.ValidationError, "movie-YYYY"):
                module.parse_record(path, "movies")

if __name__ == "__main__":
    unittest.main()

class StreamingTests(unittest.TestCase):
    def _parse(self, disney, dataset='episodes', ident='s01e01'):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / f'{ident}.json'
            path.write_text(json.dumps({'id':ident, 'titles':{'en':'Example'},'streaming':{'disney_plus': disney}}))
            return module.parse_record(path,dataset)

    def test_accepts_verified_shape(self):
        record = self._parse({'content_id':'abc-123','url':'https://www.disneyplus.com/play/abc-123'})
        self.assertEqual(record['streaming']['disney_plus']['content_id'], 'abc-123')

    def test_rejects_mismatched_content_id(self):
        with self.assertRaisesRegex(module.ValidationError, 'disagree'):
            self._parse({'content_id':'abc','url':'https://www.disneyplus.com/play/xyz'})

    def test_rejects_unsupported_playback_parameters(self):
        with self.assertRaisesRegex(module.ValidationError, 'no query/fragment'):
            self._parse({'url':'https://www.disneyplus.com/play/abc?t=30'})

    def test_rejects_unsupported_language_overrides(self):
        with self.assertRaisesRegex(module.ValidationError, 'unsupported Disney'):
            self._parse({'content_id':'abc','audio_language':'fr-CA'})

    def test_accepts_observed_catalog_fields(self):
        disney = {'content_id': 'abc', 'season': 9, 'episode': 3,
                  'titles': {'en-US': "Lisa's Sax"},
                  'audio_languages': ['en-US', 'fr-CA'],
                  'subtitle_languages': [], 'observed_at': '2026-12-06'}
        self.assertEqual(self._parse(disney)['streaming']['disney_plus'], disney)

    def test_rejects_bad_observation(self):
        for field, value in [('season', True), ('episode', 0),
                             ('titles', {'fr_ca': 'Titre'}),
                             ('audio_languages', ['en-US', 'en-US']),
                             ('subtitle_languages', ['fr_ca']),
                             ('observed_at', '2026-02-30')]:
            with self.subTest(field=field), self.assertRaises(module.ValidationError):
                self._parse({'content_id': 'abc', field: value})

    def test_rejects_provider_descriptions(self):
        with self.assertRaisesRegex(module.ValidationError, 'unsupported Disney'):
            self._parse({'content_id': 'abc', 'descriptions': {'en': 'Copy'}})

    def test_nonseason_items_accept_observations_without_episode_numbers(self):
        disney = {'content_id': 'abc', 'titles': {'en': 'Provider title'},
                  'audio_languages': ['en'], 'subtitle_languages': ['fr-CA'],
                  'observed_at': '2026-12-06'}
        for dataset, ident in [('shorts/disney-plus', 'sample-short'),
                               ('movies', 'movie-2007')]:
            with self.subTest(dataset=dataset):
                self.assertEqual(self._parse(disney, dataset, ident)['streaming']['disney_plus'], disney)
                with self.assertRaisesRegex(module.ValidationError, 'season'):
                    self._parse({**disney, 'season': 1}, dataset, ident)

    def test_exclusive_uses_named_disney_season_and_order(self):
        disney = {'content_id': 'abc', 'season': 'Exclusives', 'episode': 2,
                  'observed_at': '2026-12-06'}
        self.assertEqual(self._parse(disney, 'disney-plus-episodes', 'sdpe02')
                         ['streaming']['disney_plus'], disney)
        for changed in ({**disney, 'season': 99}, {**disney, 'episode': 0},
                        {key: value for key, value in disney.items() if key != 'season'},
                        {key: value for key, value in disney.items() if key != 'episode'}):
            with self.subTest(changed=changed), self.assertRaises(module.ValidationError):
                self._parse(changed, 'disney-plus-episodes', 'sdpe02')

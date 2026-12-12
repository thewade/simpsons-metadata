# Metadata discrepancies

Record conflicts found during source review here, including unresolved leads and
the evidence needed to settle them. A difference between sources does not by
itself establish which value should be published. Unless individually dated,
entries below were checked on 2026-11-30; they remain open unless marked resolved.

## TVDB season 0 review

The [TVDB season 0 listing](https://thetvdb.com/series/the-simpsons/seasons/official/0)
was matched to 48 Tracey Ullman shorts, 12 cataloged shorts, and the 2007 film.
See [SOURCES.md](SOURCES.md#tvdb-seasons-and-episodes) for the import scope.

### Film TVDB identity and release dates (resolved)

- **Record:** [`movie-2007`](data/movies/movie-2007.json).
- **ID decision (2026-11-30):** Keep `355231` in `tvdb` for TVDB's [season 0 episode 50](https://thetvdb.com/series/the-simpsons/episodes/355231). Add `links.tvdb_movie` for the separate [TVDB movie record](https://thetvdb.com/movies/the-simpsons-movie), ID `795`. The user chose this representation so both destinations remain available while the lookup ID stays stable.
- **Release decision (2026-11-30):** Use the domestic US theatrical opening, `2007-07-27`, as canonical `release_date`, supported by the [TVDB movie record](https://thetvdb.com/movies/the-simpsons-movie). Keep the separate US English theatrical release on that date. Add an `en` premiere entry for `2007-07-21` in Springfield, Vermont, as supplied by the maintainer and corroborated by [contemporaneous coverage](https://www.foxnews.com/story/the-simpson-movie-debuts-in-springfield-vermont). The earlier French theatrical release, `2007-07-25`, is supported by the [French CNC record](https://www.cnc.fr/professionnels/visas-et-classification/118302). The imported unqualified `2007-07-26` date had no recorded market and is superseded.

### The Longest Daycare release types

- **Record:** [`the-longest-daycare`](data/shorts/disney-plus/the-longest-daycare.json).
- **Dates:** The local first release is `2012-07-13` at theaters. [TVDB's episode page](https://thetvdb.com/series/the-simpsons/episodes/4531854) lists `2013-02-17` on FOX. [Wikisimpsons](https://simpsonswiki.com/wiki/The_Longest_Daycare) identifies February 17 as a television broadcast and also reports earlier 2012 screenings outside the US.
- **Next step:** Verify the theatrical premiere and FOX broadcast using release or broadcast records. Consider a distinct FOX `releases` entry. Check the earlier international screenings before describing July 13 as the first public release.

### The Longest Daycare French titles (regional decision, 2026-12-07)

- **Record:** [`the-longest-daycare`](data/shorts/disney-plus/the-longest-daycare.json).
- **Competing display values:** The [Québec film-classification record](https://repertoire.cinema.mcc.gouv.qc.ca/film/maggie-simpson-dans-le-jour-de-garderie-le-plus-long-368927/) lists “Maggie Simpson dans - Le jour de garderie le plus long” for its French version. The [Disney+ fr-CA page](https://www.disneyplus.com/fr-ca/browse/entity-066a121a-a89a-44a8-9f2d-56b21f0c7241) currently displays the English “Maggie Simpson in \"The Longest Daycare\"”; the [Disney+ fr-FR page](https://www.disneyplus.com/fr-fr/browse/entity-066a121a-a89a-44a8-9f2d-56b21f0c7241) displays “Dure journée pour Maggie.”
- **Decision:** Canonical `fr-CA` uses the Québec classification wording and canonical `fr-FR` uses the France Disney+ wording. Both follow the maintainer's `Maggie Simpson dans « … »` format. The provider-specific `streaming.disney_plus.titles` retain the displayed text without that normalization.
- **Next step:** Check a Québec theatrical title card or distributor material for the original punctuation, and recheck the Canadian Disney+ page if its catalog title changes.

### Tracey Ullman broadcast dates (resolved 2026-12-07)

The previous local dates followed the [Wikipedia shorts list cited in SOURCES.md](SOURCES.md#short-film-sources).
TVDB's [season 0 listing](https://thetvdb.com/series/the-simpsons/seasons/official/0)
agrees with the [Wikisimpsons production-order list](https://simpsonswiki.com/wiki/List_of_episodes_by_production_order)
on these five conflicting dates:

| Record | Previous local date | TVDB and Wikisimpsons date | Resolved U.S. Fox date |
| --- | --- | --- | --- |
| [`MG09`](data/shorts/tracey-ullman/MG09.json) | 1987-09-20 | 1987-09-22 | 1987-09-27 |
| [`MG16`](data/shorts/tracey-ullman/MG16.json) | 1987-12-12 | 1987-12-13 | 1987-12-13 |
| [`MG17`](data/shorts/tracey-ullman/MG17.json) | 1987-12-19 | 1987-12-20 | 1987-12-20 |
| [`MG28`](data/shorts/tracey-ullman/MG28.json) | 1988-05-10 | 1988-05-08 | 1988-05-08 |
| [`MG29`](data/shorts/tracey-ullman/MG29.json) | 1988-05-03 | 1988-05-01 | 1988-05-01 |

The contemporary Fox premiere listing supersedes the Ullman episode guide's
September 22 entry for MG09. The listing places the season premiere on
Sunday, September 27, 1987. [The Washington Post's Fox premiere listing](https://www.washingtonpost.com/archive/lifestyle/tv/1987/09/27/carsons-25th-anniversary-show-tv-made-movies/7f5d54a1-6df6-4ea3-a568-36042f86ce93/)

The guide supports the adopted broadcast dates for MG16, MG17, MG28, and MG29
in episodes 4W19, 4W21, 5W08, and 5W09, respectively. [Ullman episode guide](https://www.cs.cmu.edu/~aarong/from-andrew/fox/titles/tracey2.html)

### Alternate English titles

These matches have different English labels in the local record and TVDB's
[season 0 listing](https://thetvdb.com/series/the-simpsons/seasons/official/0).
The matched content appears to be the same; the title variants have not been
adopted as replacements.

| Record | Local title | TVDB title |
| --- | --- | --- |
| `MG02` | Watching Television | Watching TV |
| `MG03` | Bart Jumps | Jumping Bart |
| `MG06` | Burp Contest | Burping Contest |
| `MG15` | Bart and Dad Eat Dinner | Bart and Homer's Dinner |
| `MG19` | Grandpa and the Kids | Grampa and the Kids |
| `MG23` | The Closet | Closeted |
| `MG30` | Shut Up Simpsons | Shut Up, Simpsons |
| `MG35` | The Shell Game | Shell Game |
| `MG40` | Simpson Xmas | Simpsons Christmas |
| `MG42` | Maggie In Peril: Chapter One | Maggie in Peril (Chapter One) |
| `MG43` | Maggie In Peril: The Thrilling Conclusion | Maggie in Peril (The Thrilling Conclusion) |
| `playdate-with-destiny` | Maggie Simpson in Playdate with Destiny | Playdate with Destiny |
| `plusaversary` | Plusaversary | The Simpsons in Plusaversary |
| `rogue-not-quite-one` | Rogue Not Quite One | Maggie Simpson in “Rogue Not Quite One” |
| `the-force-awakens-from-its-nap` | The Force Awakens from Its Nap | Maggie Simpson in “The Force Awakens From Its Nap” |
| `the-longest-daycare` | Maggie Simpson in The Longest Daycare | The Longest Daycare |
| `the-simpsons-meet-the-bocellis-in-feliz-navidad` | The Simpsons Meet the Bocellis in 'Feliz Navidad' | The Simpsons Meet The Bocellis In Feliz Navidad |

**Next step:** Verify any proposed title change against original credits or
official release material. Treat punctuation, capitalization, and series prefixes
as lower priority than the wording differences.

### Good Night production code

- **Record:** [`MG01`](data/shorts/tracey-ullman/MG01.json) uses `MG01`, following the production-code source described in [SOURCES.md](SOURCES.md#short-film-sources).
- **TVDB:** Its [Good Night episode page](https://thetvdb.com/series/the-simpsons/episodes/4350173) displays production code `101`.
- **Next step:** Determine what TVDB's `101` denotes before comparing or changing production-code fields. It may use a different code system.

## TVDB seasons 1–38 review

Checked on 2026-11-30 against TVDB's [official season pages](https://thetvdb.com/series/the-simpsons), including [season 36](https://thetvdb.com/series/the-simpsons/seasons/official/36), [season 37](https://thetvdb.com/series/the-simpsons/seasons/official/37), and [season 38](https://thetvdb.com/series/the-simpsons/seasons/official/38).

### Numbering of Disney+ episodes (resolved 2026-11-30)

The former season 36 and 37 tables interleaved eight Disney+ exclusive parts
with FOX broadcasts. The [English episode list](https://en.wikipedia.org/wiki/List_of_The_Simpsons_episodes_%28season_21%E2%80%93present%29#Season_36_(2024%E2%80%932025))
marks the exclusives with no season number, and TVDB files them under season 0.
They now have six complete `sdpe` records, separate from the season tables:

| New record | Former local parts | TVDB entry |
| --- | --- | --- |
| [`sdpe01`](data/disney-plus-episodes/sdpe01.json) | `s36e10`, `s36e11` | [S00E74, O C'mon All Ye Faithful](https://thetvdb.com/series/the-simpsons/episodes/10854224) |
| [`sdpe02`](data/disney-plus-episodes/sdpe02.json) | `s36e14` | [S00E75, The Past and the Furious](https://thetvdb.com/series/the-simpsons/episodes/10958891) |
| [`sdpe03`](data/disney-plus-episodes/sdpe03.json) | `s36e18` | [S00E77, Yellow Planet](https://thetvdb.com/series/the-simpsons/episodes/11099513) |
| [`sdpe04`](data/disney-plus-episodes/sdpe04.json) | `s37e16`, `s37e17` | [S00E78, Extreme Makeover: Homer Edition](https://thetvdb.com/series/the-simpsons/episodes/11849270) |
| [`sdpe05`](data/disney-plus-episodes/sdpe05.json) | `s37e18` | [S00E79, Simpsley](https://thetvdb.com/series/the-simpsons/episodes/11853415) |
| [`sdpe06`](data/disney-plus-episodes/sdpe06.json) | `s37e19` | [S00E80, Yellow Mirror](https://thetvdb.com/series/the-simpsons/episodes/11853417) |

Season 36's later FOX records were renumbered contiguously from `s36e10` to
`s36e18`; season 37 now ends at `s37e15`. The two complete releases retain
both production codes and both overall numbers in plural fields. Each complete
record now has its unique TVDB ID.

The regular season 36 ID changes are: `s36e12` → `s36e10`, `s36e13` →
`s36e11`, `s36e15` → `s36e12`, `s36e16` → `s36e13`, `s36e17` →
`s36e14`, and `s36e19`–`s36e22` → `s36e15`–`s36e18`. The old
`s36e10` and `s36e11` IDs now denote different FOX episodes, so consumers
should rematch stored references by production code or TVDB ID.

**Disney+ presentation decision (2026-11-30):** A screenshot of the Disney+
“Exclusives” listing supplied by the maintainer shows one tile for
[*O C'mon All Ye Faithful*](https://www.disneyplus.com/play/ed114092-e308-46da-8a7c-04272cce1e45)
and one for [*Extreme Makeover: Homer Edition*](https://www.disneyplus.com/play/1173a9d5-2521-4f37-b6a1-cddbd20fb393).
Both descriptions call the title a “double-episode”; the displayed runtimes
are 45 and 48 minutes, respectively. This confirms the one-record choice for
each complete release while retaining the two part codes and overall numbers.
The screenshot confirms the listing presentation, not playback availability.

### Season 38 coverage

Checked on 2026-12-06 against the [English season 38 episode table](https://en.wikipedia.org/wiki/The_Simpsons_season_38), [TVDB season 38](https://thetvdb.com/series/the-simpsons/seasons/official/38), and the [Wikisimpsons season 38 table](https://simpsonswiki.com/wiki/Season_38). Local records `s38e01`–`s38e15` now cover the fifteen listed FOX season slots. `s38e01`–`s38e09` have dated US releases and production codes. `s38e10`–`s38e15` are scheduled entries; their projected dates have not been entered as actual releases.

**Next step:** After each scheduled broadcast, verify its actual date and production code, then add its release and overall number. Verify regional releases separately.

### Earlier non-US broadcasts

| Record | Local first English release | TVDB aired date | Current interpretation |
| --- | --- | --- | --- |
| [`s20e14`](data/episodes/s20e14.json) | 2009-03-17 | [2009-03-22](https://thetvdb.com/series/the-simpsons/seasons/official/20) | Local GB/Sky1 release precedes US/FOX. |
| [`s32e04`](data/episodes/s32e04.json) | 2020-10-18 | [2020-11-01](https://thetvdb.com/series/the-simpsons/seasons/official/32) | Local CA/Citytv release precedes US/FOX. |

The existing evidence and release details are in [SOURCES.md](SOURCES.md#us-premiere-networks). **Next step:** Retain both market-specific dates and revisit only if stronger broadcast evidence changes one of them.

### Alternate English episode titles

These 29 local titles differ from their TVDB pages while the season position and date otherwise match. The season 36 numbering differences above are excluded.

| Record | Local title | TVDB title |
| --- | --- | --- |
| [`s04e08`](data/episodes/s04e08.json) | New Kid on the Block | [The New Kid on the Block](https://thetvdb.com/series/the-simpsons/episodes/55518) |
| [`s05e10`](data/episodes/s05e10.json) | $pringfield | [$pringfield (or, How I Learned to Stop Worrying and Love Legalized Gambling)](https://thetvdb.com/series/the-simpsons/episodes/55542) |
| [`s06e25`](data/episodes/s06e25.json) | Who Shot Mr. Burns? Part 1 | [Who Shot Mr. Burns? (1)](https://thetvdb.com/series/the-simpsons/episodes/55579) |
| [`s07e01`](data/episodes/s07e01.json) | Who Shot Mr. Burns? Part 2 | [Who Shot Mr. Burns? (2)](https://thetvdb.com/series/the-simpsons/episodes/55581) |
| [`s07e03`](data/episodes/s07e03.json) | Home Sweet Homediddly-Dum-Doodily | [Home Sweet Homediddily-Dum-Doodily](https://thetvdb.com/series/the-simpsons/episodes/55583) |
| [`s07e22`](data/episodes/s07e22.json) | Raging Abe Simpson and His Grumbling Grandson | [Raging Abe Simpson and his Grumbling Grandson in: 'The Curse of the Flying Hellfish'](https://thetvdb.com/series/the-simpsons/episodes/55602) |
| [`s08e09`](data/episodes/s08e09.json) | El Viaje Misterioso de Nuestro Jomer | [El Viaje Misterioso de Nuestro Jomer (The Mysterious Voyage of Our Homer)](https://thetvdb.com/series/the-simpsons/episodes/55614) |
| [`s08e18`](data/episodes/s08e18.json) | Homer vs. the Eighteenth Amendment | [Homer vs. the 18th Amendment](https://thetvdb.com/series/the-simpsons/episodes/55623) |
| [`s12e09`](data/episodes/s12e09.json) | HOMR | [HOMЯ](https://thetvdb.com/series/the-simpsons/episodes/55709) |
| [`s12e16`](data/episodes/s12e16.json) | Bye Bye Nerdie | [Bye Bye Nerdy](https://thetvdb.com/series/the-simpsons/episodes/55716) |
| [`s13e04`](data/episodes/s13e04.json) | A Hunka Hunka Burns in Love | [Hunka Hunka Burns in Love](https://thetvdb.com/series/the-simpsons/episodes/55725) |
| [`s14e07`](data/episodes/s14e07.json) | Special Edna | [Special Edna (a.k.a. Love and Marking)](https://thetvdb.com/series/the-simpsons/episodes/55750) |
| [`s15e06`](data/episodes/s15e06.json) | Today I Am a Clown | [Today, I Am a Klown](https://thetvdb.com/series/the-simpsons/episodes/55771) |
| [`s16e21`](data/episodes/s16e21.json) | The Father, the Son, and the Holy Guest Star | [The Father, the Son & the Holy Guest Star](https://thetvdb.com/series/the-simpsons/episodes/55808) |
| [`s17e01`](data/episodes/s17e01.json) | Bonfire of the Manatees | [The Bonfire of the Manatees](https://thetvdb.com/series/the-simpsons/episodes/302862) |
| [`s18e09`](data/episodes/s18e09.json) | Kill Gil, Volumes I & II | [Kill Gil, Vol. 1 & 2](https://thetvdb.com/series/the-simpsons/episodes/313746) |
| [`s19e02`](data/episodes/s19e02.json) | Homer of Seville | [The Homer of Seville](https://thetvdb.com/series/the-simpsons/episodes/335965) |
| [`s21e08`](data/episodes/s21e08.json) | O Brother, Where Bart Thou? | [Oh Brother, Where Bart Thou?](https://thetvdb.com/series/the-simpsons/episodes/1129291) |
| [`s23e21`](data/episodes/s23e21.json) | Ned 'n Edna's Blend | [Ned 'n' Edna's Blend Agenda](https://thetvdb.com/series/the-simpsons/episodes/4321753) |
| [`s26e13`](data/episodes/s26e13.json) | Walking Big and Tall | [Walking Big & Tall](https://thetvdb.com/series/the-simpsons/episodes/5102283) |
| [`s28e12`](data/episodes/s28e12.json) | The Great Phatsby: Part One | [The Great Phatsby (1)](https://thetvdb.com/series/the-simpsons/episodes/5907330) |
| [`s28e13`](data/episodes/s28e13.json) | The Great Phatsby: Part Two | [The Great Phatsby (2)](https://thetvdb.com/series/the-simpsons/episodes/5907332) |
| [`s28e19`](data/episodes/s28e19.json) | The Caper Chase | [Caper Chase](https://thetvdb.com/series/the-simpsons/episodes/6000756) |
| [`s30e18`](data/episodes/s30e18.json) | Bart vs. Itchy and Scratchy | [Bart vs Itchy & Scratchy](https://thetvdb.com/series/the-simpsons/episodes/7063660) |
| [`s31e19`](data/episodes/s31e19.json) | Warrin' Priests | [Warrin' Priests (1)](https://thetvdb.com/series/the-simpsons/episodes/7644962) |
| [`s31e20`](data/episodes/s31e20.json) | Warrin' Priests Part Two | [Warrin' Priests (2)](https://thetvdb.com/series/the-simpsons/episodes/7644963) |
| [`s33e06`](data/episodes/s33e06.json) | A Serious Flanders (Part One) | [A Serious Flanders (1)](https://thetvdb.com/series/the-simpsons/episodes/8766829) |
| [`s33e07`](data/episodes/s33e07.json) | A Serious Flanders (Part Two) | [A Serious Flanders (2)](https://thetvdb.com/series/the-simpsons/episodes/8766830) |
| [`s35e03`](data/episodes/s35e03.json) | McMansion and Wife | [McMansion & Wife](https://thetvdb.com/series/the-simpsons/episodes/10068302) |

**Next step:** Check original credits or broadcaster material before changing a title. Differences in punctuation, expanded subtitles, and part labels may be intentional display choices.

## CRTC Télétoon French log date conflicts (open, checked 2026-12-12)

The [CRTC television program logs catalogue](https://open.canada.ca/data/en/dataset/800106c1-0b08-401e-8be2-ac45d62e662e)
contains the `TLTOON` French feed. Local extraction and source-row references are
documented in [SOURCES.md](SOURCES.md#crtc-teletoon-french-program-logs-checked-2026-12-12).

### `s32e16` Québec date

- **Record:** [`s32e16`](data/episodes/s32e16.json).
- **Competing values:** The current `fr-CA` release is `2022-06-09`. The [2022-02 CRTC ZIP](https://applications.crtc.gc.ca/OpenData/Television%20Logs/STAR2/2022/2022-02.zip) contains `2022-02/TLTOON_202202_123506568.log`, row 23687: a `PFS` program starting `2022-02-24 21:00` with the exact Québec title `Le moron de Noël`. Row 23709 continues it (`SEG`), row 23806 logs a 23:29 replay, and row 24493 logs a February 25 replay.
- **Interpretation:** The title match supports an earlier Télétoon airing than the recorded date. The June date may describe a repeat or a source-list error; that is not yet verified.
- **Next step:** Check an independent archived Télétoon schedule or contemporaneous listing for February 24 and June 9. If the February airing is confirmed, change the `fr-CA` date to `2022-02-24` and record the June airing separately only if its meaning is established.

### `s29e16` and `s29e17` numeric labels

- **Records:** [`s29e16`](data/episodes/s29e16.json) and [`s29e17`](data/episodes/s29e17.json).
- **Competing values:** The API has `fr-CA` dates `2019-03-07` and `2019-03-14`, respectively. The [2019-02 CRTC ZIP](https://applications.crtc.gc.ca/OpenData/Television%20Logs/STAR2/2019/2019-02.zip) lists `Les Simpson - 634` at `2019-02-28 20:59:58` in `2019-02/TLTOON_201902_180920491.log`, row 25407. The [2019-03 ZIP](https://applications.crtc.gc.ca/OpenData/Television%20Logs/STAR2/2019/2019-03.zip) lists `Les Simpson - 635` at `2019-03-07 21:00:03` in `2019-03/TLTOON_201903_221113324.log`, row 6032.
- **Uncertainty:** The labels resemble canonical overall numbers 634 and 635, but older CRTC `EPS#` labels demonstrably shift relative to aired order. These rows lack episode titles, so they do not independently establish which episodes aired.
- **Next step:** Find a title-bearing contemporaneous schedule, episode description, or subsequent log link that ties the February 28 and March 7 entries to specific episodes before proposing date changes.

### Québec title variants in Télétoon logs

The following title differences were checked on 2026-12-12. Each CRTC row is a
program entry on the French `TLTOON` feed, and the linked episode guide or
platform page supports the episode identity. A schedule title can differ from
an on-screen or distributor title, so these are proposed reviews rather than
automatic replacements.

| Record | Current `fr-CA` title | Logged Télétoon title and source | Identity cross-check |
| --- | --- | --- | --- |
| [`s22e10`](data/episodes/s22e10.json) | Maman et ces amis passe une belle journée | Je voudrais revoir les mères; [2018-05 CSV](https://applications.crtc.gc.ca/OpenData/Television%20Logs/BroadcastLogs_2018_Q2_M5.CSV), row 6351853 | [Episode page](https://fr.wikipedia.org/wiki/Faux_Amis_%28Les_Simpson%29) |
| [`s21e15`](data/episodes/s21e15.json) | Besame pas trop | En présence de mon avocate; [2018-04 CSV](https://applications.crtc.gc.ca/OpenData/Television%20Logs/BroadcastLogs_2018_Q2_M4.CSV), row 6052989 | [Episode page](https://simpsons.fandom.com/fr/wiki/Baiser_vol%C3%A9) |
| [`s15e10`](data/episodes/s15e10.json) | Le roman-savon de Marge | La nouille et la baleine; [2017-11 CSV](https://applications.crtc.gc.ca/OpenData/Television%20Logs/BroadcastLogs_2017_Q4_M11.CSV), row 6182072 | [Episode guide](https://fr-academic.com/dic.nsf/frwiki/1651604/1499803) |
| [`s13e18`](data/episodes/s13e18.json) | Su-Père Choqué | Je suis furieux... jaune; [2017-10 CSV](https://applications.crtc.gc.ca/OpenData/Television%20Logs/BroadcastLogs_2017_Q4_M10.CSV), row 6336276 | [Episode guide](https://fr-academic.com/dic.nsf/frwiki/1288708/) |
| [`s14e17`](data/episodes/s14e17.json) | Le cœur brisé d'Homer | L'idiot du village; [2017-11 CSV](https://applications.crtc.gc.ca/OpenData/Television%20Logs/BroadcastLogs_2017_Q4_M11.CSV), row 6171294 | [Apple TV episode page](https://tv.apple.com/ca/episode/lidiot-du-village/umc.cmc.6818s7htcwaiw2czujroi884v) |

**Next step:** Check a Québec title card, broadcaster episode listing, or
distributor record for each title. Keep the logged wording as a broadcast
variant if the canonical title has separate support; correct `titles.fr-CA`
where the current wording cannot be verified.

## Simpsons Park episode guide cross-check (2026-12-12)

### Production code for The War of Art (resolved 2026-12-12)

- **Record:** [`s25e15`](data/episodes/s25e15.json) uses `SABF10`, also listed by [Wikisimpsons](https://simpsonswiki.com/wiki/The_War_of_Art). The [Simpsons Park guide](https://simpsonspark.com/guide-des-episodes#25) lists `SABF25` for [the same episode](https://simpsonspark.com/episodes/the-war-of-art). Both listings identify it by title, overall number 545 and US air date 2014-03-23.
- **Decision:** Retain `SABF10`. The maintainer verified the production code directly on the episode's end card on 2026-12-12.

### Season 36 numbering and Disney+ release grouping

The [Simpsons Park season 36 guide](https://simpsonspark.com/guide-des-episodes#36) includes the Disney+ releases in the season sequence. The API uses the [existing FOX aired-order and Disney+ grouping decision](#numbering-of-disney-episodes-resolved-2026-11-30). The guide and API agree on the production codes and overall numbers for these rows.

| API record | Simpsons Park position |
| --- | --- |
| [`s36e10`](data/episodes/s36e10.json) | [`s36e12`](https://simpsonspark.com/episodes/l-homme-qui-volait-trop) |
| [`s36e11`](data/episodes/s36e11.json) | [`s36e13`](https://simpsonspark.com/episodes/l-pisode-de-la-bouteille) |
| [`s36e12`](data/episodes/s36e12.json) | [`s36e15`](https://simpsonspark.com/episodes/les-flandshees-d-innersimpson) |
| [`s36e13`](data/episodes/s36e13.json) | [`s36e16`](https://simpsonspark.com/episodes/le-dernier-enfler) |
| [`s36e14`](data/episodes/s36e14.json) | [`s36e17`](https://simpsonspark.com/episodes/p-s-je-te-dteste) |
| [`s36e15`](data/episodes/s36e15.json) | [`s36e19`](https://simpsonspark.com/episodes/la-ligue-abe-de-leur-moe) |
| [`s36e16`](data/episodes/s36e16.json) | [`s36e20`](https://simpsonspark.com/episodes/ragot-de-mensonges) |
| [`s36e17`](data/episodes/s36e17.json) | [`s36e21`](https://simpsonspark.com/episodes/coeur-plein-piscine-vide) |
| [`s36e18`](data/episodes/s36e18.json) | [`s36e22`](https://simpsonspark.com/episodes/des-choses-tranges) |
| [`sdpe01`](data/disney-plus-episodes/sdpe01.json) | [`s36e10`](https://simpsonspark.com/episodes/un-nol-sous-hypnose-partie-1) |
| [`sdpe01`](data/disney-plus-episodes/sdpe01.json) | [`s36e11`](https://simpsonspark.com/episodes/un-nol-sous-hypnose-partie-2) |
| [`sdpe02`](data/disney-plus-episodes/sdpe02.json) | [`s36e14`](https://simpsonspark.com/episodes/past-furious) |
| [`sdpe03`](data/disney-plus-episodes/sdpe03.json) | [`s36e18`](https://simpsonspark.com/episodes/plante-jaune) |

**Next step:** On the next guide refresh, match these entries by production code and verify the original platform against the FOX and Disney+ listings before treating any guide row as a FOX broadcast.

### English and France French title differences

The Simpsons Park values below are from the [episode guide](https://simpsonspark.com/guide-des-episodes). Individual episode pages are linked for identity. The four consecutive English mismatches at `s35e15`–`s35e18` appear shifted by one entry. Their French titles, production codes and US dates agree with the API.

| Record | Language | API title | Simpsons Park guide title |
| --- | --- | --- | --- |
| [`s01e06`](data/episodes/s01e06.json) | `fr-FR` | Ste Lisa Blues | [St Lisa Blues](https://simpsonspark.com/episodes/st-lisa-blues) |
| [`s02e02`](data/episodes/s02e02.json) | `fr-FR` | Simpson et Delila | [Simpson et Dalila](https://simpsonspark.com/episodes/simpson-et-dalila) |
| [`s02e03`](data/episodes/s02e03.json) | `fr-FR` | Simpson Horror Show | [Simpson's Horror Show](https://simpsonspark.com/episodes/simpson-s-horror-show) |
| [`s02e13`](data/episodes/s02e13.json) | `en` | Homer vs. Lisa and the 8th Commandment | [Homer vs. Lisa and the Eighth Commandment](https://simpsonspark.com/episodes/tu_ne_deroberas_point) |
| [`s03e07`](data/episodes/s03e07.json) | `fr-FR` | Simpson Horror Show II | [Les Simpson Spécial Halloween II](https://simpsonspark.com/episodes/les-simpson-spcial-halloween-ii) |
| [`s04e08`](data/episodes/s04e08.json) | `en` | New Kid on the Block | [The New Kid on the Block](https://simpsonspark.com/episodes/la-plus-belle-du-quartier) |
| [`s05e10`](data/episodes/s05e10.json) | `en` | $pringfield | [$pringfield (or, How I Learned to Stop Worrying and Love Legalized Gambling)](https://simpsonspark.com/episodes/l_enfer_du_jeu_s5) |
| [`s06e10`](data/episodes/s06e10.json) | `en` | Grampa vs. Sexual Inadequacy | [Grandpa vs. Sexual Inadequacy](https://simpsonspark.com/episodes/la_potion_magique) |
| [`s06e25`](data/episodes/s06e25.json) | `en` | Who Shot Mr. Burns? Part 1 | [Who Shot Mr. Burns? (1)](https://simpsonspark.com/episodes/qui_a_tire_sur_mr_burns_partie_1) |
| [`s06e25`](data/episodes/s06e25.json) | `fr-FR` | Qui a tiré sur M. Burns ? (Partie 1) | [Qui a tiré sur Mr Burns ? (Partie 1)](https://simpsonspark.com/episodes/qui_a_tire_sur_mr_burns_partie_1) |
| [`s07e01`](data/episodes/s07e01.json) | `en` | Who Shot Mr. Burns? Part 2 | [Who Shot Mr. Burns? (2)](https://simpsonspark.com/episodes/qui_a_tire_sur_mr_burns_partie_2) |
| [`s07e01`](data/episodes/s07e01.json) | `fr-FR` | Qui a tiré sur M. Burns ? (Partie 2) | [Qui a tiré sur Mr Burns ? (Partie 2)](https://simpsonspark.com/episodes/qui_a_tire_sur_mr_burns_partie_2) |
| [`s07e06`](data/episodes/s07e06.json) | `fr-FR` | Simpson Horror Show VI | [Les Simpson Spécial Halloween VI](https://simpsonspark.com/episodes/les_simpson_special_halloween_vi) |
| [`s07e10`](data/episodes/s07e10.json) | `fr-FR` | 138e épisode, du jamais vu ! | [138ème épisode, du jamais vu !](https://simpsonspark.com/episodes/138eme_episode_du_jamais_vu) |
| [`s07e21`](data/episodes/s07e21.json) | `fr-FR` | 22 courts-métrages sur Springfield | [Vingt deux courts métrages sur Springfield](https://simpsonspark.com/episodes/vingt_deux_courts_metrages_sur_springfield) |
| [`s07e22`](data/episodes/s07e22.json) | `en` | Raging Abe Simpson and His Grumbling Grandson | [Raging Abe Simpson and His Grumbling Grandson in "The Curse of the Flying Hellfish"](https://simpsonspark.com/episodes/grand_pere_simpson_et_le_tresor_maudit) |
| [`s08e01`](data/episodes/s08e01.json) | `fr-FR` | Simpson Horror Show VII | [The Simpson Horror Show VII](https://simpsonspark.com/episodes/the_simpson_horror_show_vii) |
| [`s08e04`](data/episodes/s08e04.json) | `fr-FR` | Le Fils indigne de M. Burns | [Le fils indigne de Mr Burns](https://simpsonspark.com/episodes/le_fils_indigne_de_mr_burns) |
| [`s08e09`](data/episodes/s08e09.json) | `en` | El Viaje Misterioso de Nuestro Jomer | [El Viaje de Nuestro Jomer (The Mysterious Voyage of Homer)](https://simpsonspark.com/episodes/le_mysterieux_voyage_d_homer) |
| [`s08e21`](data/episodes/s08e21.json) | `en` | The Old Man and the Lisa | [The Old Man and Lisa](https://simpsonspark.com/episodes/le_vieil_homme_et_lisa) |
| [`s09e04`](data/episodes/s09e04.json) | `fr-FR` | Simpson Horror Show VIII | [Spécial Halloween VIII](https://simpsonspark.com/episodes/special_halloween_viii) |
| [`s09e10`](data/episodes/s09e10.json) | `fr-FR` | Un Noël d'enfer | [Noël d'enfer](https://simpsonspark.com/episodes/noel_d_enfer) |
| [`s09e15`](data/episodes/s09e15.json) | `en` | The Last Temptation of Krust | [The Last Temptation of Krusty](https://simpsonspark.com/episodes/la_derniere_tentation_de_krusty) |
| [`s10e15`](data/episodes/s10e15.json) | `fr-FR` | La Femme au volant | [Une femme au volant](https://simpsonspark.com/episodes/une-femme-au-volant) |
| [`s10e23`](data/episodes/s10e23.json) | `en` | Thirty Minutes over Tokyo | [30 Minutes Over Tokyo](https://simpsonspark.com/episodes/le-pire-du-soleil-levant) |
| [`s11e03`](data/episodes/s11e03.json) | `fr-FR` | La Critique du lard | [La critique de lard](https://simpsonspark.com/episodes/la-critique-de-lard) |
| [`s12e16`](data/episodes/s12e16.json) | `en` | Bye Bye Nerdie | [Bye Bye Nerdy](https://simpsonspark.com/episodes/la-brute-et-les-surdous) |
| [`s12e17`](data/episodes/s12e17.json) | `en` | Simpson Safari | [Simpsons Safari](https://simpsonspark.com/episodes/le-safari-des-simpson) |
| [`s13e04`](data/episodes/s13e04.json) | `en` | A Hunka Hunka Burns in Love | [Hunka Hunka Burns in Love](https://simpsonspark.com/episodes/aphrodite-burns) |
| [`s13e21`](data/episodes/s13e21.json) | `en` | The Frying Game | [Frying Game](https://simpsonspark.com/episodes/une-chaise-pour-deux) |
| [`s14e03`](data/episodes/s14e03.json) | `en` | Bart vs. Lisa vs. the Third Grade | [Bart vs. Lisa vs. 3rd Grade](https://simpsonspark.com/episodes/frre-et-soeur-ennemis) |
| [`s14e07`](data/episodes/s14e07.json) | `en` | Special Edna | [Special Edna (a.k.a. Love and Marking)](https://simpsonspark.com/episodes/pour-l-amour-d-edna) |
| [`s14e09`](data/episodes/s14e09.json) | `en` | Strong Arms of the Ma | [The Strong Arms of the Ma](https://simpsonspark.com/episodes/les-muscles-de-marge) |
| [`s15e06`](data/episodes/s15e06.json) | `en` | Today I Am a Clown | [Today I Am a Klown](https://simpsonspark.com/episodes/enfin_clown) |
| [`s15e09`](data/episodes/s15e09.json) | `fr-FR` | Robotflop | [Roboflop](https://simpsonspark.com/episodes/roboflop) |
| [`s15e16`](data/episodes/s15e16.json) | `en` | The Wandering Juvie | [Wandering Juvie](https://simpsonspark.com/episodes/fugue_pour_menottes_a_4_mains) |
| [`s15e16`](data/episodes/s15e16.json) | `fr-FR` | Fugue pour menottes à quatre mains | [Fugue pour menottes à 4 mains](https://simpsonspark.com/episodes/fugue_pour_menottes_a_4_mains) |
| [`s15e19`](data/episodes/s15e19.json) | `fr-FR` | Tartman, le vengeur masqué | [Tarteman, le vengeur masqué](https://simpsonspark.com/episodes/tarteman_le_vengeur_masque) |
| [`s16e21`](data/episodes/s16e21.json) | `en` | The Father, the Son, and the Holy Guest Star | [Father, Son and Holy Guest-Star](https://simpsonspark.com/episodes/le_pere_le_fils_et_le_saint_d_esprit) |
| [`s17e03`](data/episodes/s17e03.json) | `en` | Milhouse of Sand and Fog | [Millhouse Of Sand And Fog](https://simpsonspark.com/episodes/serial_piegeurs) |
| [`s17e18`](data/episodes/s17e18.json) | `fr-FR` | Histoires d'eau | [Histoire d'eau](https://simpsonspark.com/episodes/histoire_d_eau) |
| [`s18e09`](data/episodes/s18e09.json) | `en` | Kill Gil, Volumes I & II | [Kill Gil (Parts I & II)](https://simpsonspark.com/episodes/kill_gil_volumes_1_et_2) |
| [`s18e09`](data/episodes/s18e09.json) | `fr-FR` | Kill Gill, volumes 1 et 2 | [Kill Gil, Volumes 1 et 2](https://simpsonspark.com/episodes/kill_gil_volumes_1_et_2) |
| [`s18e13`](data/episodes/s18e13.json) | `fr-FR` | Tous les huit ans | [Tous les 8 ans](https://simpsonspark.com/episodes/tous_les_huit_ans) |
| [`s18e22`](data/episodes/s18e22.json) | `fr-FR` | Infos sans gros mot | [Info sans gros mots](https://simpsonspark.com/episodes/info_sans_gros_mots) |
| [`s21e16`](data/episodes/s21e16.json) | `en` | The Greatest Story Ever D'ohed | [The Greatest Story Ever Doh'd](https://simpsonspark.com/episodes/la_plus_grande_hisoire_jamais_ratee) |
| [`s25e03`](data/episodes/s25e03.json) | `fr-FR` | Quatre regrets et un enterrement | [4 regrets et un enterrement](https://simpsonspark.com/episodes/four-regrettings-and-a-funeral) |
| [`s25e21`](data/episodes/s25e21.json) | `fr-FR` | La Fête de quartier / Pay Pal | [Pay Pal](https://simpsonspark.com/episodes/pay-pal) |
| [`s28e12`](data/episodes/s28e12.json) | `en` | The Great Phatsby: Part One | [The Great Phatsby, Part One (60 min)](https://simpsonspark.com/episodes/phatsby-le-magnifique-1-2) |
| [`s28e19`](data/episodes/s28e19.json) | `en` | The Caper Chase | [Caper Chase](https://simpsonspark.com/episodes/the-caper-chase) |
| [`s28e21`](data/episodes/s28e21.json) | `fr-FR` | Le Blues de Moho | [Moho House](https://simpsonspark.com/episodes/moho-house) |
| [`s28e22`](data/episodes/s28e22.json) | `fr-FR` | Une ville de chiens | [Dogtown](https://simpsonspark.com/episodes/dogtown) |
| [`s30e10`](data/episodes/s30e10.json) | `fr-FR` | C'est la trentième saison ! | [C'est la 30ème saison](https://simpsonspark.com/episodes/c-est-la-30e-saison) |
| [`s31e19`](data/episodes/s31e19.json) | `fr-FR` | Prêtres en guerre | [Prêtres en guerre - Première partie](https://simpsonspark.com/episodes/prtres-en-guerre-premire-partie) |
| [`s31e20`](data/episodes/s31e20.json) | `en` | Warrin' Priests Part Two | [Warrin' Priests Part 2](https://simpsonspark.com/episodes/prtres-en-guerre-deuxime-partie) |
| [`s31e20`](data/episodes/s31e20.json) | `fr-FR` | Prêtres en guerre (Partie 2) | [Prêtres en guerre - Deuxième partie](https://simpsonspark.com/episodes/prtres-en-guerre-deuxime-partie) |
| [`s33e06`](data/episodes/s33e06.json) | `en` | A Serious Flanders (Part One) | [A Serious Flanders (1)](https://simpsonspark.com/episodes/a-serious-flanders%C2%A0-part-1) |
| [`s33e07`](data/episodes/s33e07.json) | `en` | A Serious Flanders (Part Two) | [A Serious Flanders (2)](https://simpsonspark.com/episodes/a-serious-flanders%C2%A0-parts-2) |
| [`s35e02`](data/episodes/s35e02.json) | `en` | A Mid-Childhood Night's Dream | [A Mid-Childhood's Night Dream](https://simpsonspark.com/episodes/songe-d-une-nuit-d-enfance) |
| [`s35e15`](data/episodes/s35e15.json) | `en` | Cremains of the Day | [The Yellow Lotus](https://simpsonspark.com/episodes/jour-de-crmation) |
| [`s35e16`](data/episodes/s35e16.json) | `en` | The Tell-Tale Pants | [Cremains of the Day](https://simpsonspark.com/episodes/la-culotte-rvlatrice) |
| [`s35e17`](data/episodes/s35e17.json) | `en` | The Tipping Point | [The Tell-Tale Pants](https://simpsonspark.com/episodes/le-problme-des-pourboires) |
| [`s35e18`](data/episodes/s35e18.json) | `en` | Bart's Brain | [The Tipping Point](https://simpsonspark.com/episodes/le-cerveau-de-bart) |
| [`sdpe01`](data/disney-plus-episodes/sdpe01.json) | `en` | O C'mon All Ye Faithful | [O C'mon All Ye Faithful (Part 1)](https://simpsonspark.com/episodes/un-nol-sous-hypnose-partie-1) |
| [`sdpe01`](data/disney-plus-episodes/sdpe01.json) | `fr-FR` | Un Noël sous hypnose | [Un Noël sous hypnose (Partie 1)](https://simpsonspark.com/episodes/un-nol-sous-hypnose-partie-1) |
| [`sdpe01`](data/disney-plus-episodes/sdpe01.json) | `en` | O C'mon All Ye Faithful | [O C'mon All Ye Faithful (Part 2)](https://simpsonspark.com/episodes/un-nol-sous-hypnose-partie-2) |
| [`sdpe01`](data/disney-plus-episodes/sdpe01.json) | `fr-FR` | Un Noël sous hypnose | [Un Noël sous hypnose (Partie 2)](https://simpsonspark.com/episodes/un-nol-sous-hypnose-partie-2) |
| [`sdpe03`](data/disney-plus-episodes/sdpe03.json) | `fr-FR` | Yellow Planet | [Planète jaune](https://simpsonspark.com/episodes/plante-jaune) |

**Next step:** Compare wording with original title cards or broadcaster and distributor listings in the relevant market. For the four season 35 rows, compare the [English season 35 episode table](https://en.wikipedia.org/wiki/The_Simpsons_season_35) and each episode page before adopting any English title from the guide.

### Guide coverage gap

The API records `s37e09`–`s37e15`, `s38e01`–`s38e15`, and `sdpe04`–`sdpe06` have no verified match. The [season 37 listing](https://simpsonspark.com/episodes-de-la-saison-37) ends at episode 8, and the [season 38 listing](https://simpsonspark.com/episodes-de-la-saison-38) has no episode rows. The [main guide](https://simpsonspark.com/guide-des-episodes) also omits the three later Disney+ releases.

**Next step:** Recheck the guide and season listings for additions, then confirm new episode links by production code or by title and release date.

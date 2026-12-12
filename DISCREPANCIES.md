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

## INAthèque France broadcast notices (checked 2026-12-12)

### s17e03 France broadcast title

- **Record:** [`s17e03`](data/episodes/s17e03.json).
- **Competing values:** The [2006-09-24 Canal+ first-broadcast notice](https://catalogue.ina.fr/doc/TV-RADIO/TV_3181255.001/serial-piegeurs) and the API use “Serial piégeurs”. The [2006-09-27 Canal+ repeat notice](https://catalogue.ina.fr/doc/TV-RADIO/TV_3184125.001/serial-piegeurs) uses “Sérial piégeurs”.
- **Decision:** Keep “Serial piégeurs” based on the first-broadcast notice. The accented form is documented as a catalogue variant.
- **Next step:** Check the French title card or a contemporaneous Canal+ programme listing to establish whether the accented spelling appeared on air or in channel material.

### s25e15 France premiere

- **Record:** [`s25e15`](data/episodes/s25e15.json).
- **Competing claims:** The API currently uses `2018-03-31` as the France release date, consistent with the France date in [Simpsons Park](https://simpsonspark.com/episodes/the-war-of-art). INA's [W9 notice for 2018-03-31](https://catalogue.ina.fr/doc/TV-RADIO/SA_717106.015/la-guerre-de-l-art) confirms an airing at 20:15:23 and labels it `Rediffusé`.
- **Uncertainty:** The repeat label calls the premiere interpretation into question. An earlier France airing and its date are unverified.
- **Next step:** Check W9 and Canal+ schedules before 2018-03-31, including the [INA day and channel searches](https://catalogue.ina.fr/), for a title-bearing notice or a first-broadcast listing. Retain the current date pending verification.

## INAthèque catalogue-wide date audit (checked 2026-12-12)

These are open France television findings from the [INA audit](SOURCES.md#catalogue-wide-episode-audit). The API date comes from the linked repository record. An INA status describes the selected broadcast notice. A repeat can imply an earlier showing without establishing its date or channel.

### Earlier broadcast than the API date

Check the direct notice against a contemporary listing for the earlier date and the API date. Confirm the episode through the synopsis or English title and check which channel carried the first France broadcast before revising a release.

| Episode | API France date | Earlier INA broadcast | INA status |
| --- | --- | --- | --- |
| [`s10e05`](data/episodes/s10e05.json) | 1999-09-28 ([episode reference](https://fr.wikipedia.org/wiki/Homer_fait_son_cin%C3%A9ma)) | [1999-09-25, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1226202.001/homer-fait-son-cinema) | Rediffusé |
| [`s11e04`](data/episodes/s11e04.json) | 2000-10-29 ([episode reference](https://fr.wikipedia.org/wiki/Simpson_Horror_Show_X)) | [2000-09-07, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1506824.001/simpson-horror-show-x) | Première diffusion |
| [`s12e04`](data/episodes/s12e04.json) | 2001-09-08 ([episode reference](https://fr.wikipedia.org/wiki/Touche_pas_%C3%A0_ma_for%C3%AAt)) | [2001-09-03, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1794947.003/touche-pas-a-ma-foret) | Première diffusion |
| [`s14e06`](data/episodes/s14e06.json) | 2003-11-10 ([episode reference](https://fr.wikipedia.org/wiki/Qui_veut_tuer_Homer_%3F)) | [2003-10-11, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2418544.001/qui-veut-tuer-homer) | Première diffusion |
| [`s16e01`](data/episodes/s16e01.json) | 2005-09-10 ([episode reference](https://fr.wikipedia.org/wiki/Simpson_Horror_Show_XV)) | [2005-09-05, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2916956.001/simpson-horror-show-15) | Première diffusion |
| [`s16e08`](data/episodes/s16e08.json) | 2005-09-20 ([episode reference](https://fr.wikipedia.org/wiki/D%C3%A9luge_au_stade)) | [2005-09-14, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2926835.001/deluge-au-stade) | Première diffusion |
| [`s16e10`](data/episodes/s16e10.json) | 2005-09-19 ([episode reference](https://fr.wikipedia.org/wiki/Mariage_%C3%A0_tout_prix)) | [2005-09-16, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2929263.001/mariage-a-tout-prix) | Première diffusion |
| [`s16e14`](data/episodes/s16e14.json) | 2005-09-29 ([episode reference](https://fr.wikipedia.org/wiki/Le_Bon,_les_Brutes_et_la_Balance)) | [2005-09-23, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2932338.001/le-bon-les-brutes-et-la-balance-the-seven-beer-snitch) | Première diffusion |
| [`s17e15`](data/episodes/s17e15.json) | 2006-12-10 ([episode reference](https://fr.wikipedia.org/wiki/%C3%89change_d'%C3%A9pouses)) | [2006-12-09, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_3235129.001/echange-d-epouses) | Crypté multidiffusé |
| [`s17e21`](data/episodes/s17e21.json) | 2006-12-29 ([episode reference](https://fr.wikipedia.org/wiki/Le_Vrai_Descendant_du_singe)) | [2006-12-28, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_3251995.001/le-vrai-descendant-du-singe) | Première diffusion |
| [`s18e01`](data/episodes/s18e01.json) | 2007-09-03 ([episode reference](https://fr.wikipedia.org/wiki/Parrain_par_int%C3%A9rim)) | [2007-09-02, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_3429241.001/parrain-par-interim) | Crypté première diffusion |
| [`s21e15`](data/episodes/s21e15.json) | 2011-01-09 ([episode reference](https://fr.wikipedia.org/wiki/Baiser_vol%C3%A9_(%C3%A9pisode_des_Simpson))) | [2011-01-02, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4363590.001/baiser-vole) | Rediffusé |
| [`s21e23`](data/episodes/s21e23.json) | 2011-03-06 ([episode reference](https://fr.wikipedia.org/wiki/Moe,_moche_et_m%C3%A9chant)) | [2011-03-03, Canal + Family](https://catalogue.ina.fr/doc/TV-RADIO/SA_294373.034/moe-moche-et-mechant) | Rediffusé |
| [`s27e21`](data/episodes/s27e21.json) | 2018-12-16 ([episode reference](https://fr.wikipedia.org/wiki/Simprovise)) | [2018-12-15, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_776023.025/simprovise) | Rediffusé |

### API date matches an INA repeat

Search the same channel and earlier France channels for a first-broadcast notice. If the date matches only a repeat, verify whether the current source reports the first airing on a different channel, a premiere in a different market, or the documented repeat itself.

<details>
<summary>210 episodes with repeat notices on the recorded date</summary>

| Episode | API France date | INA broadcast | INA status |
| --- | --- | --- | --- |
| [`s06e18`](data/episodes/s06e18.json) | 2006-06-19 ([episode reference](https://fr.wikipedia.org/wiki/Burns_fait_son_cin%C3%A9ma)) | [2006-06-19, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_99690.015/burns-fait-son-cinema) | Rediffusé |
| [`s06e22`](data/episodes/s06e22.json) | 2006-06-20 ([episode reference](https://fr.wikipedia.org/wiki/Salut_l'artiste_(Les_Simpson))) | [2006-06-20, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_99772.016/salut-l-artiste) | Rediffusé |
| [`s09e01`](data/episodes/s09e01.json) | 1998-09-05 ([episode reference](https://fr.wikipedia.org/wiki/Homer_contre_New_York)) | [1998-09-05, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_929926.001/homer-contre-new-york) | Rediffusé |
| [`s09e02`](data/episodes/s09e02.json) | 1998-09-12 ([episode reference](https://fr.wikipedia.org/wiki/Le_Principal_principal)) | [1998-09-12, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_932447.001/le-principal-principal) | Rediffusé |
| [`s09e05`](data/episodes/s09e05.json) | 1998-09-26 ([episode reference](https://fr.wikipedia.org/wiki/Le_Papa_flingueur)) | [1998-09-26, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_948648.001/le-papa-flingueur) | Rediffusé |
| [`s09e06`](data/episodes/s09e06.json) | 1998-10-03 ([episode reference](https://fr.wikipedia.org/wiki/Fou_de_foot_(Les_Simpson))) | [1998-10-03, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_956443.001/fou-de-foot) | Rediffusé |
| [`s09e07`](data/episodes/s09e07.json) | 1998-10-10 ([episode reference](https://fr.wikipedia.org/wiki/M%C3%A8re_hindoue,_fils_indigne)) | [1998-10-10, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_961684.001/mere-hindoue-fils-indigne) | Rediffusé |
| [`s09e08`](data/episodes/s09e08.json) | 1998-10-17 ([episode reference](https://fr.wikipedia.org/wiki/Les_Ailes_du_d%C3%A9lire)) | [1998-10-17, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_963759.001/les-ailes-du-delire) | Rediffusé |
| [`s09e09`](data/episodes/s09e09.json) | 1998-10-24 ([episode reference](https://fr.wikipedia.org/wiki/Marge_Business)) | [1998-10-24, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_968791.001/marge-business) | Rediffusé |
| [`s09e11`](data/episodes/s09e11.json) | 1998-12-05 ([episode reference](https://fr.wikipedia.org/wiki/Simpsonnerie_chantante)) | [1998-12-05, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_997132.001/simpsonnerie-chantante) | Rediffusé |
| [`s09e12`](data/episodes/s09e12.json) | 1998-11-14 ([episode reference](https://fr.wikipedia.org/wiki/Un_dr%C3%B4le_de_man%C3%A8ge)) | [1998-11-14, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_985058.001/un-drole-de-manege) | Rediffusé |
| [`s09e13`](data/episodes/s09e13.json) | 1998-11-21 ([episode reference](https://fr.wikipedia.org/wiki/Un_coup_de_pied_aux_cultes)) | [1998-11-21, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_990086.001/un-coup-de-pied-aux-cultes) | Rediffusé |
| [`s09e14`](data/episodes/s09e14.json) | 1999-01-02 ([episode reference](https://fr.wikipedia.org/wiki/Les_Petits_Sauvages)) | [1999-01-02, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1019961.001/les-petits-sauvages) | Rediffusé |
| [`s09e16`](data/episodes/s09e16.json) | 1998-12-12 ([episode reference](https://fr.wikipedia.org/wiki/Pour_l'amour_de_Moe)) | [1998-12-12, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1000976.001/pour-l-amour-de-moe) | Rediffusé |
| [`s09e17`](data/episodes/s09e17.json) | 1998-12-19 ([episode reference](https://fr.wikipedia.org/wiki/La_Mal%C3%A9diction_des_Simpson)) | [1998-12-19, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1008084.001/la-malediction-des-simpson) | Rediffusé |
| [`s09e18`](data/episodes/s09e18.json) | 1998-11-28 ([episode reference](https://fr.wikipedia.org/wiki/La_Cl%C3%A9_magique)) | [1998-11-28, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_992848.001/la-cle-magique) | Rediffusé |
| [`s09e19`](data/episodes/s09e19.json) | 1999-01-09 ([episode reference](https://fr.wikipedia.org/wiki/Un_Homer_%C3%A0_la_mer)) | [1999-01-09, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1025553.001/un-homer-a-la-mer) | Rediffusé |
| [`s10e01`](data/episodes/s10e01.json) | 1999-09-04 ([episode reference](https://fr.wikipedia.org/wiki/La_Graisse_antique)) | [1999-09-04, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1206849.001/la-graisse-antique) | Rediffusé |
| [`s10e02`](data/episodes/s10e02.json) | 1999-09-11 ([episode reference](https://fr.wikipedia.org/wiki/La_Derni%C3%A8re_Invention_d'Homer)) | [1999-09-11, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1215533.001/la-derniere-invention-d-homer) | Rediffusé |
| [`s10e03`](data/episodes/s10e03.json) | 1999-09-22 ([episode reference](https://fr.wikipedia.org/wiki/L%C3%A9zards_populaires)) | [1999-09-22, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1218962.004/lezards-populaires) | Crypté rediffusé |
| [`s10e06`](data/episodes/s10e06.json) | 1999-10-02 ([episode reference](https://fr.wikipedia.org/wiki/Hippie_Hip_Hourra_!)) | [1999-10-02, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1229384.001/hippie-hip-hourra) | Rediffusé |
| [`s10e09`](data/episodes/s10e09.json) | 1999-11-27 ([episode reference](https://fr.wikipedia.org/wiki/Homer,_garde_du_corps)) | [1999-11-27, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1273306.001/homer-garde-du-corps) | Rediffusé |
| [`s10e10`](data/episodes/s10e10.json) | 1999-11-06 ([episode reference](https://fr.wikipedia.org/wiki/Fiesta_%C3%A0_Las_Vegas)) | [1999-11-06, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1261900.001/fiesta-a-las-vegas) | Rediffusé |
| [`s10e13`](data/episodes/s10e13.json) | 1999-11-20 ([episode reference](https://fr.wikipedia.org/wiki/Max_Simpson)) | [1999-11-20, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1265705.001/max-simpson) | Rediffusé |
| [`s10e16`](data/episodes/s10e16.json) | 1999-12-11 ([episode reference](https://fr.wikipedia.org/wiki/C'est_dur_la_culture)) | [1999-12-11, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1284041.001/c-est-dur-la-culture) | Rediffusé |
| [`s11e01`](data/episodes/s11e01.json) | 2000-09-04 ([episode reference](https://fr.wikipedia.org/wiki/Mel_Gibson_les_cloches)) | [2000-09-04, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1506547.001/mel-gibson-les-cloches) | Rediffusé |
| [`s11e02`](data/episodes/s11e02.json) | 2000-09-05 ([episode reference](https://fr.wikipedia.org/wiki/La_Pilule_qui_rend_sage)) | [2000-09-05, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1506609.001/la-pilule-qui-rend-sage) | Rediffusé |
| [`s11e07`](data/episodes/s11e07.json) | 2000-09-11 ([episode reference](https://fr.wikipedia.org/wiki/Huit_d'un_coup)) | [2000-09-11, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1512858.001/huit-d-un-coup-eight-misbehavin-s) | Rediffusé |
| [`s11e08`](data/episodes/s11e08.json) | 2000-10-25 ([episode reference](https://fr.wikipedia.org/wiki/Homer_et_sa_bande)) | [2000-10-25, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1553917.001/homer-et-sa-bande-take-my-wife-slize) | Rediffusé |
| [`s11e11`](data/episodes/s11e11.json) | 2000-09-14 ([episode reference](https://fr.wikipedia.org/wiki/Il_%C3%A9tait_une_%C2%AB_foi_%C2%BB)) | [2000-09-14, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1513199.001/il-etait-une-foi-faith-off) | Rediffusé |
| [`s11e12`](data/episodes/s11e12.json) | 2000-10-26 ([episode reference](https://fr.wikipedia.org/wiki/La_Grande_Vie_(Les_Simpson))) | [2000-10-26, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1554253.001/la-grande-vie) | Rediffusé |
| [`s11e13`](data/episodes/s11e13.json) | 2000-10-09 ([episode reference](https://fr.wikipedia.org/wiki/Courses_%C3%A9piques)) | [2000-10-09, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1542120.001/courses-epiques-saddlesore-gallactica) | Rediffusé |
| [`s11e15`](data/episodes/s11e15.json) | 2000-10-11 ([episode reference](https://fr.wikipedia.org/wiki/Missionnaire_impossible)) | [2000-10-11, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1542389.001/missionnaire-impossible-missionary-impossible) | Rediffusé |
| [`s11e16`](data/episodes/s11e16.json) | 2000-10-12 ([episode reference](https://fr.wikipedia.org/wiki/Bi%C3%A8re_qui_coule_amasse_mousse)) | [2000-10-12, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1542475.001/biere-qui-coule-amasse-mousse) | Rediffusé |
| [`s11e18`](data/episodes/s11e18.json) | 2000-10-13 ([episode reference](https://fr.wikipedia.org/wiki/Sobre_Barney_%C2%AB_Alcooliques_Non_Anonymes_%C2%BB)) | [2000-10-13, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1542505.001/sobre-barney-alcooliques-non-anonymes-days-of-wine-and-d-oh-ses) | Rediffusé |
| [`s11e19`](data/episodes/s11e19.json) | 2000-11-08 ([episode reference](https://fr.wikipedia.org/wiki/Folie_hom%C3%A9rique)) | [2000-11-08, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1563632.001/folies-homeriques-kill-the-alligator-and-run) | Crypté rediffusé |
| [`s11e20`](data/episodes/s11e20.json) | 2000-11-09 ([episode reference](https://fr.wikipedia.org/wiki/Tais-toi_et_danse_!)) | [2000-11-09, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1563764.001/tais-toi-et-danse-last-tap-dance-in-springfield) | Rediffusé |
| [`s11e21`](data/episodes/s11e21.json) | 2000-11-10 ([episode reference](https://fr.wikipedia.org/wiki/Marge_Folies)) | [2000-11-10, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_1563807.001/marge-folies-it-s-a-mad-mad-mad-mad-marge) | Rediffusé |
| [`s13e08`](data/episodes/s13e08.json) | 2002-11-30 ([episode reference](https://fr.wikipedia.org/wiki/La_Chasse_au_sucre)) | [2002-11-30, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2164343.001/la-chasse-au-sucre-sweets-and-sour-marge) | Rediffusé |
| [`s13e18`](data/episodes/s13e18.json) | 2002-11-25 ([episode reference](https://fr.wikipedia.org/wiki/Papa_furax)) | [2002-11-25, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2165567.001/papa-furax-i-m-furious) | Crypté multidiffusé |
| [`s14e02`](data/episodes/s14e02.json) | 2003-11-08 ([episode reference](https://fr.wikipedia.org/wiki/Homer_Like_a_Rolling_Stone)) | [2003-11-08, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2437896.001/homer-like-a-rolling-stone) | Rediffusé |
| [`s14e08`](data/episodes/s14e08.json) | 2003-10-25 ([episode reference](https://fr.wikipedia.org/wiki/Pour_l'amour_de_Lisa)) | [2003-10-25, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2428680.001/pour-l-amour-de-lisa) | Rediffusé |
| [`s14e09`](data/episodes/s14e09.json) | 2003-11-15 ([episode reference](https://fr.wikipedia.org/wiki/Les_Muscles_de_Marge)) | [2003-11-15, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2443274.001/les-muscles-de-marge) | Rediffusé |
| [`s14e10`](data/episodes/s14e10.json) | 2003-11-22 ([episode reference](https://fr.wikipedia.org/wiki/La_Foi_d'Homer)) | [2003-11-22, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2446477.001/la-foi-d-homer) | Rediffusé |
| [`s14e11`](data/episodes/s14e11.json) | 2003-11-29 ([episode reference](https://fr.wikipedia.org/wiki/Homer_va_le_payer)) | [2003-11-29, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2452479.001/homer-va-le-payer-barting-over) | Rediffusé |
| [`s14e12`](data/episodes/s14e12.json) | 2003-12-06 ([episode reference](https://fr.wikipedia.org/wiki/La_Reine_de_l'orthographe)) | [2003-12-06, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2456519.001/la-reine-de-l-orthographe) | Rediffusé |
| [`s14e13`](data/episodes/s14e13.json) | 2003-12-13 ([episode reference](https://fr.wikipedia.org/wiki/Le_P%C3%A9ch%C3%A9_de_Ned)) | [2003-12-13, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2461986.001/le-peche-de-ned) | Rediffusé |
| [`s14e14`](data/episodes/s14e14.json) | 2003-12-20 ([episode reference](https://fr.wikipedia.org/wiki/Le_D%C3%A9put%C3%A9_Krusty)) | [2003-12-20, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2467883.001/le-depute-krusty) | Rediffusé |
| [`s14e15`](data/episodes/s14e15.json) | 2003-12-27 ([episode reference](https://fr.wikipedia.org/wiki/Homer_patron_de_la_centrale)) | [2003-12-27, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2470382.001/homer-patron-de-la-centrale) | Rediffusé |
| [`s14e16`](data/episodes/s14e16.json) | 2003-12-17 ([episode reference](https://fr.wikipedia.org/wiki/La_Guerre_pour_les_%C3%A9toiles)) | [2003-12-17, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2465278.001/la-guerre-pour-les-etoiles-scuse-me-while-i-miss-the-sky) | Crypté rediffusé |
| [`s14e17`](data/episodes/s14e17.json) | 2003-12-18 ([episode reference](https://fr.wikipedia.org/wiki/Le_Gay_Pied)) | [2003-12-18, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2466479.001/le-gay-pied-three-gays-of-the-condo) | Crypté rediffusé |
| [`s14e18`](data/episodes/s14e18.json) | 2003-12-20 ([episode reference](https://fr.wikipedia.org/wiki/Le_Tube_qui_tue)) | [2003-12-20, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2468249.001/le-tube-qui-tue-dude-where-s-my-ranch) | Crypté rediffusé |
| [`s14e19`](data/episodes/s14e19.json) | 2003-12-22 ([episode reference](https://fr.wikipedia.org/wiki/Le_Chien-chien_%C3%A0_son_Homer)) | [2003-12-22, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2468516.001/le-chien-chien-a-son-homer-old-yeller-belly) | Crypté rediffusé |
| [`s14e20`](data/episodes/s14e20.json) | 2003-12-23 ([episode reference](https://fr.wikipedia.org/wiki/Marge,_chauffeur_de_ma%C3%AEtre)) | [2003-12-23, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2468618.001/marge-chauffeur-de-maitre-brake-my-wife-please) | Crypté rediffusé |
| [`s14e21`](data/episodes/s14e21.json) | 2003-12-24 ([episode reference](https://fr.wikipedia.org/wiki/Et_la_cavalerie_arriva)) | [2003-12-24, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2468711.001/et-la-cavalerie-arriva) | Crypté rediffusé |
| [`s14e22`](data/episodes/s14e22.json) | 2003-12-25 ([episode reference](https://fr.wikipedia.org/wiki/Moe,_le_baby-sitter)) | [2003-12-25, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2469072.001/moe-le-baby-sitter-moe-baby-blues) | Crypté rediffusé |
| [`s15e22`](data/episodes/s15e22.json) | 2004-11-09 ([episode reference](https://fr.wikipedia.org/wiki/Le_Canard_d%C3%A9cha%C3%AEn%C3%A9_(Les_Simpson))) | [2004-11-09, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2696259.001/le-canard-dechaine-fraudcast-news) | Crypté rediffusé |
| [`s16e04`](data/episodes/s16e04.json) | 2005-09-08 ([episode reference](https://fr.wikipedia.org/wiki/Le_Mal_de_m%C3%A8re)) | [2005-09-08, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_2920341.001/le-mal-de-mere) | Multidiffusé |
| [`s18e03`](data/episodes/s18e03.json) | 2007-09-05 ([episode reference](https://fr.wikipedia.org/wiki/C'est_moi_qui_l'ai_fait_!)) | [2007-09-05, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_3434249.001/c-est-moi-qui-l-ai-fait) | Crypté rediffusé |
| [`s18e11`](data/episodes/s18e11.json) | 2007-09-17 ([episode reference](https://fr.wikipedia.org/wiki/La_vengeance_est_un_plat_qui_se_mange_trois_fois)) | [2007-09-17, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_3442001.001/la-vengeance-est-un-plat-qui-se-mange-trois-fois) | Multidiffusé |
| [`s19e18`](data/episodes/s19e18.json) | 2008-10-20 ([episode reference](https://fr.wikipedia.org/wiki/Lisa_fait_son_festival)) | [2008-10-20, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_3751365.001/lisa-fait-son-festival) | Rediffusé |
| [`s19e19`](data/episodes/s19e19.json) | 2008-10-21 ([episode reference](https://fr.wikipedia.org/wiki/Mona_de_l'au-del%C3%A0)) | [2008-10-21, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_3752479.001/mona-de-l-au-dela) | Rediffusé |
| [`s19e20`](data/episodes/s19e20.json) | 2008-10-22 ([episode reference](https://fr.wikipedia.org/wiki/Tout_sur_Lisa)) | [2008-10-22, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_3752062.001/tout-sur-lisa) | Rediffusé |
| [`s20e18`](data/episodes/s20e18.json) | 2009-11-13 ([episode reference](https://fr.wikipedia.org/wiki/Mon_p%C3%A8re_avait_tort)) | [2009-11-13, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4057218.001/mon-pere-avait-tort) | Crypté multidiffusé |
| [`s21e02`](data/episodes/s21e02.json) | 2010-09-12 ([episode reference](https://fr.wikipedia.org/wiki/La_R%C3%A9ponse_de_Bart)) | [2010-09-12, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4281472.001/la-reponse-de-bart) | Rediffusé |
| [`s21e03`](data/episodes/s21e03.json) | 2010-09-19 ([episode reference](https://fr.wikipedia.org/wiki/L'Insurg%C3%A9e_(Les_Simpson))) | [2010-09-19, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4285447.001/l-insurgee) | Rediffusé |
| [`s21e06`](data/episodes/s21e06.json) | 2010-10-10 ([episode reference](https://fr.wikipedia.org/wiki/Farces_et_agapes)) | [2010-10-10, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4302177.001/farces-et-agapes) | Rediffusé |
| [`s21e08`](data/episodes/s21e08.json) | 2010-10-24 ([episode reference](https://fr.wikipedia.org/wiki/Le_Fr%C3%A8re_de_Bart)) | [2010-10-24, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4315462.001/le-frere-de-bart) | Rediffusé |
| [`s21e09`](data/episodes/s21e09.json) | 2010-11-07 ([episode reference](https://fr.wikipedia.org/wiki/Une_le%C3%A7on_de_vie)) | [2010-11-07, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4323137.001/une-lecon-de-vie) | Rediffusé |
| [`s21e10`](data/episodes/s21e10.json) | 2010-11-21 ([episode reference](https://fr.wikipedia.org/wiki/Il_%C3%A9tait_une_fois_%C3%A0_Springfield)) | [2010-11-21, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4332636.001/il-etait-une-fois-a-springfield) | Rediffusé |
| [`s21e12`](data/episodes/s21e12.json) | 2010-12-05 ([episode reference](https://fr.wikipedia.org/wiki/La_Reine_du_balai)) | [2010-12-05, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4341994.001/la-reine-du-balai) | Rediffusé |
| [`s21e16`](data/episodes/s21e16.json) | 2011-01-16 ([episode reference](https://fr.wikipedia.org/wiki/La_Plus_Grande_Histoire_jamais_rat%C3%A9e)) | [2011-01-16, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4371211.001/la-plus-grande-histoire-jamais-ratee) | Rediffusé |
| [`s21e21`](data/episodes/s21e21.json) | 2011-02-20 ([episode reference](https://fr.wikipedia.org/wiki/Le_Mot_de_Moe)) | [2011-02-20, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4405992.001/le-mot-de-moe) | Rediffusé |
| [`s23e09`](data/episodes/s23e09.json) | 2012-10-01 ([episode reference](https://fr.wikipedia.org/wiki/Le_Futur_pass%C3%A9)) | [2012-10-01, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4806041.001/le-futur-passe) | Rediffusé |
| [`s23e17`](data/episodes/s23e17.json) | 2012-10-11 ([episode reference](https://fr.wikipedia.org/wiki/A%C3%AFe,_robot_!)) | [2012-10-11, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4811204.001/them-robot) | Rediffusé |
| [`s23e18`](data/episodes/s23e18.json) | 2012-10-12 ([episode reference](https://fr.wikipedia.org/wiki/Un_enfant_%C3%A7a_trompe_%C3%A9norm%C3%A9ment)) | [2012-10-12, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4811564.001/beware-my-cheating-bart) | Rediffusé |
| [`s23e19`](data/episodes/s23e19.json) | 2012-10-15 ([episode reference](https://fr.wikipedia.org/wiki/Un_truc_super_%C3%A0_ne_jamais_refaire)) | [2012-10-15, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4813222.001/a-totally-fun-thing-that-bart-will-never-do-again) | Rediffusé |
| [`s23e20`](data/episodes/s23e20.json) | 2012-10-16 ([episode reference](https://fr.wikipedia.org/wiki/L'Espion_qui_m'aidait)) | [2012-10-16, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4813684.001/the-spy-who-learned-me) | Rediffusé |
| [`s23e21`](data/episodes/s23e21.json) | 2012-10-17 ([episode reference](https://fr.wikipedia.org/wiki/Les_Ned_et_Edna_unis)) | [2012-10-17, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4813916.001/ned-n-edna-s-blend) | Rediffusé |
| [`s23e22`](data/episodes/s23e22.json) | 2012-10-18 ([episode reference](https://fr.wikipedia.org/wiki/Lisa_devient_Gaga)) | [2012-10-18, Canal +](https://catalogue.ina.fr/doc/TV-RADIO/TV_4815611.001/lisa-goes-gaga) | Rediffusé |
| [`s24e01`](data/episodes/s24e01.json) | 2018-01-27 ([episode reference](https://fr.wikipedia.org/wiki/%C3%80_la_recherche_de_l'ex)) | [2018-01-27, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_705830.014/a-la-recherche-de-l-ex) | Rediffusé |
| [`s24e02`](data/episodes/s24e02.json) | 2018-01-27 ([episode reference](https://fr.wikipedia.org/wiki/Simpson_Horror_Show_XXIII)) | [2018-01-27, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_705830.015/simpson-horror-show-xxiii) | Rediffusé |
| [`s24e03`](data/episodes/s24e03.json) | 2018-01-27 ([episode reference](https://fr.wikipedia.org/wiki/Na%C3%AEtre_ou_ne_pas_na%C3%AEtre_(Les_Simpson))) | [2018-01-27, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_705830.016/naitre-ou-ne-pas-naitre) | Rediffusé |
| [`s24e04`](data/episodes/s24e04.json) | 2018-01-27 ([episode reference](https://fr.wikipedia.org/wiki/Gone_Papi_Gone)) | [2018-01-27, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_705830.017/gone-papi-gone) | Rediffusé |
| [`s24e05`](data/episodes/s24e05.json) | 2018-01-27 ([episode reference](https://fr.wikipedia.org/wiki/Dan_le_bouclier)) | [2018-01-27, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_705830.018/dan-le-bouclier) | Rediffusé |
| [`s24e06`](data/episodes/s24e06.json) | 2018-02-03 ([episode reference](https://fr.wikipedia.org/wiki/L'Arbre_miraculeux)) | [2018-02-03, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_706839.014/l-arbre-miraculeux) | Rediffusé |
| [`s24e07`](data/episodes/s24e07.json) | 2018-02-03 ([episode reference](https://fr.wikipedia.org/wiki/La_Cool_Attitude)) | [2018-02-03, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_706839.015/la-cool-attitude) | Rediffusé |
| [`s24e08`](data/episodes/s24e08.json) | 2018-02-03 ([episode reference](https://fr.wikipedia.org/wiki/Nom_d'un_chien)) | [2018-02-03, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_706839.016/nom-d-un-chien) | Rediffusé |
| [`s24e09`](data/episodes/s24e09.json) | 2018-02-03 ([episode reference](https://fr.wikipedia.org/wiki/Homer_entre_en_pr%C3%A9pa)) | [2018-02-03, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_706839.017/homer-entre-en-prepa) | Rediffusé |
| [`s24e10`](data/episodes/s24e10.json) | 2018-02-03 ([episode reference](https://fr.wikipedia.org/wiki/Un_test_avant_d'essayer)) | [2018-02-03, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_706839.018/un-test-avant-d-essayer) | Rediffusé |
| [`s24e11`](data/episodes/s24e11.json) | 2018-02-10 ([episode reference](https://fr.wikipedia.org/wiki/%C3%80_tuteur-tuteur_ennemi)) | [2018-02-10, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_707798.014/a-tuteur-tuteur-ennemi) | Rediffusé |
| [`s24e12`](data/episodes/s24e12.json) | 2018-02-10 ([episode reference](https://fr.wikipedia.org/wiki/Les_Al%C3%A9as_de_l'amour)) | [2018-02-10, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_707798.015/les-aleas-de-l-amour) | Rediffusé |
| [`s24e13`](data/episodes/s24e13.json) | 2018-02-10 ([episode reference](https://fr.wikipedia.org/wiki/Adulte_une_fois)) | [2018-02-10, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_707798.016/adulte-une-fois) | Rediffusé |
| [`s24e14`](data/episodes/s24e14.json) | 2018-02-10 ([episode reference](https://fr.wikipedia.org/wiki/Charmeur_grand-p%C3%A8re)) | [2018-02-10, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_707798.017/charmeur-grand-pere) | Rediffusé |
| [`s24e15`](data/episodes/s24e15.json) | 2018-02-10 ([episode reference](https://fr.wikipedia.org/wiki/Au_beurre_noir)) | [2018-02-10, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_707798.018/au-beurre-noir) | Rediffusé |
| [`s24e17`](data/episodes/s24e17.json) | 2018-02-17 ([episode reference](https://fr.wikipedia.org/wiki/Ce_que_veulent_les_femmes_anim%C3%A9es)) | [2018-02-17, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_708731.015/ce-que-veulent-les-femmes-animees) | Rediffusé |
| [`s24e18`](data/episodes/s24e18.json) | 2018-02-17 ([episode reference](https://fr.wikipedia.org/wiki/Pinaise_fiction)) | [2018-02-17, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_708731.016/pinaise-fiction) | Rediffusé |
| [`s24e19`](data/episodes/s24e19.json) | 2018-02-17 ([episode reference](https://fr.wikipedia.org/wiki/Whisky_Bizness)) | [2018-02-17, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_708731.017/whisky-bizness) | Rediffusé |
| [`s24e20`](data/episodes/s24e20.json) | 2018-02-17 ([episode reference](https://fr.wikipedia.org/wiki/Un_talent_cach%C3%A9)) | [2018-02-17, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_708731.018/un-talent-cache) | Rediffusé |
| [`s24e21`](data/episodes/s24e21.json) | 2018-02-24 ([episode reference](https://fr.wikipedia.org/wiki/La_Saga_de_Carl)) | [2018-02-24, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_709653.014/la-saga-de-carl) | Rediffusé |
| [`s24e22`](data/episodes/s24e22.json) | 2018-02-24 ([episode reference](https://fr.wikipedia.org/wiki/Les_Dangers_du_train)) | [2018-02-24, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_709653.015/les-dangers-du-train) | Rediffusé |
| [`s25e01`](data/episodes/s25e01.json) | 2018-02-24 ([episode reference](https://fr.wikipedia.org/wiki/Homerland)) | [2018-02-24, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_709653.016/homerland) | Rediffusé |
| [`s25e02`](data/episodes/s25e02.json) | 2018-03-03 ([episode reference](https://fr.wikipedia.org/wiki/Simpson_Horror_Show_XXIV)) | [2018-03-03, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_710701.014/simpson-horror-show-xxiv) | Rediffusé |
| [`s25e04`](data/episodes/s25e04.json) | 2018-03-03 ([episode reference](https://fr.wikipedia.org/wiki/On_ne_vit_qu'une_fois_(Les_Simpson))) | [2018-03-03, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_710701.016/on-ne-vit-qu-une-fois) | Rediffusé |
| [`s25e05`](data/episodes/s25e05.json) | 2018-03-10 ([episode reference](https://fr.wikipedia.org/wiki/L'Instinct_paternel)) | [2018-03-10, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_714215.014/l-instinct-paternel) | Rediffusé |
| [`s25e06`](data/episodes/s25e06.json) | 2018-03-10 ([episode reference](https://fr.wikipedia.org/wiki/Belle_Lisa_ou_Isabelle)) | [2018-03-10, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_714215.015/belle-lisa-ou-isabelle) | Rediffusé |
| [`s25e07`](data/episodes/s25e07.json) | 2018-03-10 ([episode reference](https://fr.wikipedia.org/wiki/Bart_se_fait_avoir)) | [2018-03-10, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_714215.016/bart-se-fait-avoir) | Rediffusé |
| [`s25e08`](data/episodes/s25e08.json) | 2018-03-17 ([episode reference](https://fr.wikipedia.org/wiki/No%C3%ABl_blanc_(Les_Simpson))) | [2018-03-17, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_715153.019/noel-blanc) | Rediffusé |
| [`s25e09`](data/episodes/s25e09.json) | 2018-03-17 ([episode reference](https://fr.wikipedia.org/wiki/Piratez_cet_%C3%A9pisode)) | [2018-03-17, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_715153.021/piratez-cet-episode) | Rediffusé |
| [`s25e10`](data/episodes/s25e10.json) | 2018-03-17 ([episode reference](https://fr.wikipedia.org/wiki/Le_Mariage_du_blob)) | [2018-03-17, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_715153.022/le-mariage-du-blob) | Rediffusé |
| [`s25e11`](data/episodes/s25e11.json) | 2018-03-24 ([episode reference](https://fr.wikipedia.org/wiki/Vu_%C3%A0_la_t%C3%A9l%C3%A9_(Les_Simpson))) | [2018-03-24, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_716104.014/vu-a-la-tele) | Rediffusé |
| [`s25e12`](data/episodes/s25e12.json) | 2018-03-24 ([episode reference](https://fr.wikipedia.org/wiki/Diggs)) | [2018-03-24, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_716104.015/diggs) | Rediffusé |
| [`s25e13`](data/episodes/s25e13.json) | 2018-03-24 ([episode reference](https://fr.wikipedia.org/wiki/L'Homme_qui_en_voulait_trop)) | [2018-03-24, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_716104.016/l-homme-qui-en-voulait-trop) | Rediffusé |
| [`s25e14`](data/episodes/s25e14.json) | 2018-03-31 ([episode reference](https://fr.wikipedia.org/wiki/Un_hiver_de_r%C3%AAve)) | [2018-03-31, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_717106.014/un-hiver-de-reve) | Rediffusé |
| [`s25e15`](data/episodes/s25e15.json) | 2018-03-31 ([episode reference](https://fr.wikipedia.org/wiki/La_Guerre_de_l'art)) | [2018-03-31, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_717106.015/la-guerre-de-l-art) | Rediffusé |
| [`s25e16`](data/episodes/s25e16.json) | 2018-03-31 ([episode reference](https://fr.wikipedia.org/wiki/Joue_pas_les_arbitres)) | [2018-03-31, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_717106.016/joue-pas-les-arbitres) | Rediffusé |
| [`s25e17`](data/episodes/s25e17.json) | 2018-04-07 ([episode reference](https://fr.wikipedia.org/wiki/Luca$)) | [2018-04-07, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_718039.014/luca) | Rediffusé |
| [`s25e18`](data/episodes/s25e18.json) | 2018-04-07 ([episode reference](https://fr.wikipedia.org/wiki/Le_Futur_Avenir)) | [2018-04-07, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_718039.015/le-futur-avenir) | Rediffusé |
| [`s25e19`](data/episodes/s25e19.json) | 2018-04-07 ([episode reference](https://fr.wikipedia.org/wiki/Bart_fait_des_b%C3%A9b%C3%A9s)) | [2018-04-07, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_718039.016/bart-fait-des-bebes) | Rediffusé |
| [`s25e20`](data/episodes/s25e20.json) | 2018-06-02 ([episode reference](https://fr.wikipedia.org/wiki/Embrique-moi)) | [2018-06-02, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_725582.014/embrique-moi) | Rediffusé |
| [`s25e22`](data/episodes/s25e22.json) | 2018-04-14 ([episode reference](https://fr.wikipedia.org/wiki/Le_Prix_de_la_l%C3%A2chet%C3%A9)) | [2018-04-14, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_718995.016/le-prix-de-la-lachete) | Rediffusé |
| [`s26e01`](data/episodes/s26e01.json) | 2018-04-21 ([episode reference](https://fr.wikipedia.org/wiki/Le_Cafard_du_clown)) | [2018-04-21, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_719894.014/le-cafard-du-clown) | Rediffusé |
| [`s26e02`](data/episodes/s26e02.json) | 2018-04-21 ([episode reference](https://fr.wikipedia.org/wiki/Le_Naufrage_des_relations)) | [2018-04-21, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_719894.015/le-naufrage-des-relations) | Rediffusé |
| [`s26e03`](data/episodes/s26e03.json) | 2018-04-28 ([episode reference](https://fr.wikipedia.org/wiki/Super_franchise-moi)) | [2018-04-28, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_720900.014/super-franchise-moi) | Rediffusé |
| [`s26e04`](data/episodes/s26e04.json) | 2018-04-28 ([episode reference](https://fr.wikipedia.org/wiki/Simpson_Horror_Show_XXV)) | [2018-04-28, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_720900.015/simpson-horror-show-xxv) | Rediffusé |
| [`s26e05`](data/episodes/s26e05.json) | 2018-05-05 ([episode reference](https://fr.wikipedia.org/wiki/Fric-frack)) | [2018-05-05, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_721810.014/fric-frack) | Rediffusé |
| [`s26e06`](data/episodes/s26e06.json) | 2018-05-05 ([episode reference](https://fr.wikipedia.org/wiki/Simpsorama_(%C3%A9pisode_des_Simpson))) | [2018-05-05, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_721810.015/simpsorama) | Rediffusé |
| [`s26e07`](data/episodes/s26e07.json) | 2018-05-12 ([episode reference](https://fr.wikipedia.org/wiki/Dr%C3%B4le_de_camping)) | [2018-05-12, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_722705.014/drole-de-camping) | Rediffusé |
| [`s26e08`](data/episodes/s26e08.json) | 2018-05-12 ([episode reference](https://fr.wikipedia.org/wiki/Covercraft)) | [2018-05-12, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_722705.015/covercraft) | Rediffusé |
| [`s26e09`](data/episodes/s26e09.json) | 2018-05-26 ([episode reference](https://fr.wikipedia.org/wiki/Pas_chez_soi_pour_No%C3%ABl)) | [2018-05-26, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_724660.014/pas-chez-soi-pour-noel) | Rediffusé |
| [`s26e10`](data/episodes/s26e10.json) | 2018-05-26 ([episode reference](https://fr.wikipedia.org/wiki/L'Homme_qui_vint_pour_%C3%AAtre_le_d%C3%AEner)) | [2018-05-26, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_724660.015/l-homme-qui-vint-pour-etre-le-diner) | Rediffusé |
| [`s26e11`](data/episodes/s26e11.json) | 2018-06-02 ([episode reference](https://fr.wikipedia.org/wiki/Le_Nouvel_Ami_de_Bart)) | [2018-06-02, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_725582.016/le-nouvel-ami-de-bart) | Rediffusé |
| [`s26e12`](data/episodes/s26e12.json) | 2018-06-16 ([episode reference](https://fr.wikipedia.org/wiki/Le_Musk_qui_venait_d'ailleurs)) | [2018-06-16, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_737657.014/le-musk-qui-venait-d-ailleurs) | Rediffusé |
| [`s26e13`](data/episodes/s26e13.json) | 2018-06-16 ([episode reference](https://fr.wikipedia.org/wiki/Grand_et_Fort)) | [2018-06-16, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_737657.015/grand-et-fort) | Rediffusé |
| [`s26e14`](data/episodes/s26e14.json) | 2018-06-16 ([episode reference](https://fr.wikipedia.org/wiki/Taxi_Girl_(Les_Simpson))) | [2018-06-16, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_737657.016/taxi-girl) | Rediffusé |
| [`s26e15`](data/episodes/s26e15.json) | 2018-09-22 ([episode reference](https://fr.wikipedia.org/wiki/Le_Baby-sitter_(Les_Simpson))) | [2018-09-22, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_758716.014/le-baby-sitter) | Rediffusé |
| [`s26e16`](data/episodes/s26e16.json) | 2018-09-22 ([episode reference](https://fr.wikipedia.org/wiki/Police_du_ciel)) | [2018-09-22, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_758716.015/police-du-ciel) | Rediffusé |
| [`s26e18`](data/episodes/s26e18.json) | 2018-09-22 ([episode reference](https://fr.wikipedia.org/wiki/Maman_Bulldozer)) | [2018-09-22, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_758716.016/maman-bulldozer) | Rediffusé |
| [`s26e19`](data/episodes/s26e19.json) | 2018-09-22 ([episode reference](https://fr.wikipedia.org/wiki/Les_enfants_se_battent_bien)) | [2018-09-22, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_758716.017/les-enfants-se-battent-bien) | Rediffusé |
| [`s26e20`](data/episodes/s26e20.json) | 2018-09-29 ([episode reference](https://fr.wikipedia.org/wiki/Les_Vieux_Coucous)) | [2018-09-29, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_759746.015/les-vieux-coucous) | Rediffusé |
| [`s26e21`](data/episodes/s26e21.json) | 2018-09-29 ([episode reference](https://fr.wikipedia.org/wiki/Brute_de_brute)) | [2018-09-29, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_759746.013/brute-de-brute) | Rediffusé |
| [`s26e22`](data/episodes/s26e22.json) | 2018-09-29 ([episode reference](https://fr.wikipedia.org/wiki/Math_elle_aime)) | [2018-09-29, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_759746.014/math-elle-aime) | Rediffusé |
| [`s27e01`](data/episodes/s27e01.json) | 2018-10-06 ([episode reference](https://fr.wikipedia.org/wiki/Le_R%C3%AAve_de_tout_homme)) | [2018-10-06, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_760709.018/le-reve-de-tout-homme) | Rediffusé |
| [`s27e02`](data/episodes/s27e02.json) | 2018-10-06 ([episode reference](https://fr.wikipedia.org/wiki/Enqu%C3%AAte_fumeuse)) | [2018-10-06, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_760709.019/enquete-fumeuse) | Rediffusé |
| [`s27e03`](data/episodes/s27e03.json) | 2018-10-06 ([episode reference](https://fr.wikipedia.org/wiki/Manque_de_taffe)) | [2018-10-06, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_760709.020/manque-de-taffe) | Rediffusé |
| [`s27e04`](data/episodes/s27e04.json) | 2018-10-27 ([episode reference](https://fr.wikipedia.org/wiki/Halloween_d'horreur)) | [2018-10-27, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_764122.016/halloween-d-horreur) | Rediffusé |
| [`s27e05`](data/episodes/s27e05.json) | 2018-10-27 ([episode reference](https://fr.wikipedia.org/wiki/Simpson_Horror_Show_XXVI)) | [2018-10-27, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_764122.017/simpson-horror-show-xxvi) | Rediffusé |
| [`s27e06`](data/episodes/s27e06.json) | 2018-10-20 ([episode reference](https://fr.wikipedia.org/wiki/Une_amie_pr%C3%A9cieuse)) | [2018-10-20, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_762785.016/une-amie-precieuse) | Rediffusé |
| [`s27e07`](data/episodes/s27e07.json) | 2018-10-20 ([episode reference](https://fr.wikipedia.org/wiki/Lisa_avec_un_s)) | [2018-10-20, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_762785.017/lisa-avec-un-s) | Rediffusé |
| [`s27e08`](data/episodes/s27e08.json) | 2018-10-20 ([episode reference](https://fr.wikipedia.org/wiki/Les_Chemins_de_la_gloire_(Les_Simpson))) | [2018-10-20, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_762785.018/les-chemins-de-la-gloire) | Rediffusé |
| [`s27e09`](data/episodes/s27e09.json) | 2018-11-03 ([episode reference](https://fr.wikipedia.org/wiki/Enfantin_(Les_Simpson))) | [2018-11-03, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_765103.016/enfantin) | Rediffusé |
| [`s27e10`](data/episodes/s27e10.json) | 2018-11-03 ([episode reference](https://fr.wikipedia.org/wiki/Code_fille)) | [2018-11-03, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_765103.017/code-fille) | Rediffusé |
| [`s27e11`](data/episodes/s27e11.json) | 2018-11-03 ([episode reference](https://fr.wikipedia.org/wiki/Ados_mutants_%C3%A0_cause_du_lait)) | [2018-11-03, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_765103.018/ados-mutants-a-cause-du-lait) | Rediffusé |
| [`s27e12`](data/episodes/s27e12.json) | 2018-11-24 ([episode reference](https://fr.wikipedia.org/wiki/Beaucoup_d'Apu_pour_un_seul_bien)) | [2018-11-24, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_772214.014/beaucoup-d-apu-pour-un-seul-bien) | Rediffusé |
| [`s27e13`](data/episodes/s27e13.json) | 2018-11-24 ([episode reference](https://fr.wikipedia.org/wiki/L'amour_est_dans_le_N2-O2-Ar-CO2-Ne-He-CH4)) | [2018-11-24, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_772214.015/l-amour-est-dans-le-n2-o2-ar-co2-ne-he-ch4) | Rediffusé |
| [`s27e14`](data/episodes/s27e14.json) | 2018-11-24 ([episode reference](https://fr.wikipedia.org/wiki/Chagrin_constant)) | [2018-11-24, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_772214.016/chagrin-constant) | Rediffusé |
| [`s27e15`](data/episodes/s27e15.json) | 2018-12-01 ([episode reference](https://fr.wikipedia.org/wiki/Lisa_v%C3%A9t%C3%A9rinaire)) | [2018-12-01, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_773582.017/lisa-veterinaire) | Rediffusé |
| [`s27e16`](data/episodes/s27e16.json) | 2018-12-01 ([episode reference](https://fr.wikipedia.org/wiki/Les_Chroniques_Marge-iennes)) | [2018-12-01, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_773582.018/les-chroniques-marge-iennes) | Rediffusé |
| [`s27e17`](data/episodes/s27e17.json) | 2018-12-01 ([episode reference](https://fr.wikipedia.org/wiki/La_Cage_au_fol)) | [2018-12-01, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_773582.019/la-cage-au-fol) | Rediffusé |
| [`s27e18`](data/episodes/s27e18.json) | 2018-12-08 ([episode reference](https://fr.wikipedia.org/wiki/Lisa_retrouve_Marge)) | [2018-12-08, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_774766.017/lisa-retrouve-marge) | Rediffusé |
| [`s27e19`](data/episodes/s27e19.json) | 2018-12-08 ([episode reference](https://fr.wikipedia.org/wiki/Fland_canyon)) | [2018-12-08, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_774766.018/fland-canyon) | Rediffusé |
| [`s27e20`](data/episodes/s27e20.json) | 2018-12-08 ([episode reference](https://fr.wikipedia.org/wiki/Souvenirs_de_Paris)) | [2018-12-08, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_774766.019/souvenirs-de-paris) | Rediffusé |
| [`s27e22`](data/episodes/s27e22.json) | 2018-12-16 ([episode reference](https://fr.wikipedia.org/wiki/L'orange_est_le_nouveau_jaune)) | [2018-12-16, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_776023.026/l-orange-est-le-nouveau-jaune) | Rediffusé |
| [`s28e01`](data/episodes/s28e01.json) | 2018-12-29 ([episode reference](https://fr.wikipedia.org/wiki/Souvenirs_d'enfance_(Les_Simpson))) | [2018-12-29, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_779100.018/souvenirs-d-enfance) | Rediffusé |
| [`s28e02`](data/episodes/s28e02.json) | 2018-12-29 ([episode reference](https://fr.wikipedia.org/wiki/Amis_et_Famille)) | [2018-12-29, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_779100.019/amis-et-famille) | Rediffusé |
| [`s28e03`](data/episodes/s28e03.json) | 2018-12-29 ([episode reference](https://fr.wikipedia.org/wiki/La_Ville_(Les_Simpson))) | [2018-12-29, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_779100.020/la-ville) | Rediffusé |
| [`s28e04`](data/episodes/s28e04.json) | 2018-10-27 ([episode reference](https://fr.wikipedia.org/wiki/Simpson_Horror_Show_XXVII)) | [2018-10-27, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_764122.018/simpson-horror-show-xxvii) | Rediffusé |
| [`s28e05`](data/episodes/s28e05.json) | 2018-12-29 ([episode reference](https://fr.wikipedia.org/wiki/Faites_confiance_mais_clarifiez)) | [2018-12-29, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_779100.021/faites-confiance-mais-clarifiez) | Rediffusé |
| [`s28e06`](data/episodes/s28e06.json) | 2019-03-02 ([episode reference](https://fr.wikipedia.org/wiki/Amis_mais_pas_trop)) | [2019-03-02, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_801790.015/amis-mais-pas-trop) | Rediffusé |
| [`s28e07`](data/episodes/s28e07.json) | 2019-03-02 ([episode reference](https://fr.wikipedia.org/wiki/Week-end_dingue_%C3%A0_La_Havane)) | [2019-03-02, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_801790.016/week-end-dingue-a-la-havane) | Rediffusé |
| [`s28e08`](data/episodes/s28e08.json) | 2019-03-02 ([episode reference](https://fr.wikipedia.org/wiki/La_Paternit%C3%A9_(Les_Simpson))) | [2019-03-02, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_801790.017/la-paternite) | Rediffusé |
| [`s28e09`](data/episodes/s28e09.json) | 2019-01-05 ([episode reference](https://fr.wikipedia.org/wiki/Une_journ%C3%A9e_particuli%C3%A8re_(Les_Simpson))) | [2019-01-05, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_780045.018/une-journee-particuliere) | Rediffusé |
| [`s28e10`](data/episodes/s28e10.json) | 2019-01-05 ([episode reference](https://fr.wikipedia.org/wiki/L'%C3%89trange_No%C3%ABl_de_Krusty)) | [2019-01-05, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_780045.019/l-etrange-noel-de-krusty) | Rediffusé |
| [`s28e11`](data/episodes/s28e11.json) | 2019-01-05 ([episode reference](https://fr.wikipedia.org/wiki/Cochon_de_Burns)) | [2019-01-05, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_780045.020/cochon-de-burns) | Rediffusé |
| [`s28e12`](data/episodes/s28e12.json) | 2019-01-12 ([episode reference](https://fr.wikipedia.org/wiki/Phatsby_le_Magnifique)) | [2019-01-12, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_781246.014/phatsby-le-magnifique-1ere-partie) | Rediffusé |
| [`s28e13`](data/episodes/s28e13.json) | 2019-01-12 ([episode reference](https://fr.wikipedia.org/wiki/Phatsby_le_Magnifique)) | [2019-01-12, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_781246.015/phatsby-le-magnifique-2eme-partie) | Rediffusé |
| [`s28e14`](data/episodes/s28e14.json) | 2019-01-12 ([episode reference](https://fr.wikipedia.org/wiki/Fastcarraldo)) | [2019-01-12, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_781246.016/fastcarraldo) | Rediffusé |
| [`s28e15`](data/episodes/s28e15.json) | 2019-01-26 ([episode reference](https://fr.wikipedia.org/wiki/Le_Chapeau_magique)) | [2019-01-26, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_784769.014/le-chapeau-magique) | Rediffusé |
| [`s28e17`](data/episodes/s28e17.json) | 2019-01-26 ([episode reference](https://fr.wikipedia.org/wiki/22_pour_30)) | [2019-01-26, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_784769.016/22-pour-30) | Rediffusé |
| [`s28e18`](data/episodes/s28e18.json) | 2019-02-02 ([episode reference](https://fr.wikipedia.org/wiki/La_Montre_paternelle)) | [2019-02-02, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_786656.014/la-montre-paternelle) | Rediffusé |
| [`s28e19`](data/episodes/s28e19.json) | 2019-02-02 ([episode reference](https://fr.wikipedia.org/wiki/Professeur_Homer)) | [2019-02-02, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_786656.015/professeur-homer) | Rediffusé |
| [`s28e20`](data/episodes/s28e20.json) | 2019-02-02 ([episode reference](https://fr.wikipedia.org/wiki/%C3%80_la_recherche_de_Mister_Goodbart)) | [2019-02-02, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_786656.016/a-la-recherche-de-mister-goodbart) | Rediffusé |
| [`s28e21`](data/episodes/s28e21.json) | 2019-02-09 ([episode reference](https://fr.wikipedia.org/wiki/Le_Blues_de_Moho)) | [2019-02-09, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_790163.013/le-blues-de-moho) | Rediffusé |
| [`s28e22`](data/episodes/s28e22.json) | 2019-02-09 ([episode reference](https://fr.wikipedia.org/wiki/Une_ville_de_chiens)) | [2019-02-09, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_790163.014/une-ville-de-chiens) | Rediffusé |
| [`s29e01`](data/episodes/s29e01.json) | 2019-02-09 ([episode reference](https://fr.wikipedia.org/wiki/Les_Serfson)) | [2019-02-09, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_790163.015/les-serfson) | Rediffusé |
| [`s29e02`](data/episodes/s29e02.json) | 2019-02-16 ([episode reference](https://fr.wikipedia.org/wiki/Springfield_Splendor)) | [2019-02-16, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_794851.013/springfield-splendor) | Rediffusé |
| [`s29e03`](data/episodes/s29e03.json) | 2019-02-16 ([episode reference](https://fr.wikipedia.org/wiki/B%C3%A9b%C3%A9_siffleur)) | [2019-02-16, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_794851.014/bebe-siffleur) | Rediffusé |
| [`s29e04`](data/episodes/s29e04.json) | 2019-02-16 ([episode reference](https://fr.wikipedia.org/wiki/Simpson_Horror_Show_XXVIII)) | [2019-02-16, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_794851.015/simpson-horror-show-xxviii) | Rediffusé |
| [`s29e08`](data/episodes/s29e08.json) | 2019-03-09 ([episode reference](https://fr.wikipedia.org/wiki/L'Opus_de_Lisa)) | [2019-03-09, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_802839.015/l-opus-de-lisa) | Rediffusé |
| [`s29e09`](data/episodes/s29e09.json) | 2019-03-09 ([episode reference](https://fr.wikipedia.org/wiki/Port%C3%A9_disparu_(Les_Simpson))) | [2019-03-09, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_802839.016/porte-disparu) | Rediffusé |
| [`s29e10`](data/episodes/s29e10.json) | 2019-03-09 ([episode reference](https://fr.wikipedia.org/wiki/Ha-Ha_Land)) | [2019-03-09, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_802839.017/ha-ha-land) | Rediffusé |
| [`s29e11`](data/episodes/s29e11.json) | 2019-03-16 ([episode reference](https://fr.wikipedia.org/wiki/Professeur_testeur)) | [2019-03-16, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_805040.015/professeur-testeur) | Rediffusé |
| [`s29e12`](data/episodes/s29e12.json) | 2019-03-16 ([episode reference](https://fr.wikipedia.org/wiki/Homer_est_l%C3%A0_o%C3%B9_n'est_pas_l'art)) | [2019-03-16, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_805040.016/homer-est-la-ou-n-est-pas-l-art) | Rediffusé |
| [`s29e13`](data/episodes/s29e13.json) | 2019-03-16 ([episode reference](https://fr.wikipedia.org/wiki/Sans_titre_(Les_Simpson))) | [2019-03-16, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_805040.017/sans-titre) | Rediffusé |
| [`s29e14`](data/episodes/s29e14.json) | 2019-03-30 ([episode reference](https://fr.wikipedia.org/wiki/La_Peur_du_clown)) | [2019-03-30, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_809023.015/la-peur-du-clown) | Rediffusé |
| [`s29e15`](data/episodes/s29e15.json) | 2019-03-30 ([episode reference](https://fr.wikipedia.org/wiki/Une_bonne_lecture_ne_reste_pas_impunie)) | [2019-03-30, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_809023.016/une-bonne-lecture-ne-reste-pas-impunie) | Rediffusé |
| [`s29e18`](data/episodes/s29e18.json) | 2019-03-30 ([episode reference](https://fr.wikipedia.org/wiki/Pardon_et_Regret)) | [2019-03-30, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_809023.017/pardon-et-regret) | Rediffusé |
| [`s30e01`](data/episodes/s30e01.json) | 2020-04-11 ([episode reference](https://fr.wikipedia.org/wiki/Bart_n'est_pas_mort)) | [2020-04-11, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_968978.012/bart-n-est-pas-mort) | Multidiffusé |
| [`s30e02`](data/episodes/s30e02.json) | 2020-04-11 ([episode reference](https://fr.wikipedia.org/wiki/H%C3%B4tel_des_c%C5%93urs_bris%C3%A9s)) | [2020-04-11, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_968978.013/hotel-des-coeurs-brises) | Multidiffusé |
| [`s30e03`](data/episodes/s30e03.json) | 2020-04-18 ([episode reference](https://fr.wikipedia.org/wiki/Autoroute_pour_le_paradis)) | [2020-04-18, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_973725.012/autoroute-pour-le-paradis) | Multidiffusé |
| [`s30e04`](data/episodes/s30e04.json) | 2020-04-18 ([episode reference](https://fr.wikipedia.org/wiki/Simpson_Horror_Show_XXIX)) | [2020-04-18, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_973725.013/simpson-horror-show-xxix) | Multidiffusé |
| [`s30e05`](data/episodes/s30e05.json) | 2020-04-25 ([episode reference](https://fr.wikipedia.org/wiki/Autonhomer)) | [2020-04-25, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_974773.015/autonhomer) | Multidiffusé |
| [`s30e06`](data/episodes/s30e06.json) | 2020-04-25 ([episode reference](https://fr.wikipedia.org/wiki/De_Russie_sans_amour)) | [2020-04-25, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_974773.016/de-russie-sans-amour) | Multidiffusé |
| [`s30e07`](data/episodes/s30e07.json) | 2020-05-02 ([episode reference](https://fr.wikipedia.org/wiki/Maman_travaille)) | [2020-05-02, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_975795.015/maman-travaille) | Multidiffusé |
| [`s30e08`](data/episodes/s30e08.json) | 2020-05-02 ([episode reference](https://fr.wikipedia.org/wiki/Krusty_le_clown_(Les_Simpson,_saison_30))) | [2020-05-02, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_975795.016/krusty-le-clown) | Multidiffusé |
| [`s30e09`](data/episodes/s30e09.json) | 2020-05-09 ([episode reference](https://fr.wikipedia.org/wiki/Daddicus_Finch)) | [2020-05-09, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_976891.015/daddicus-finch) | Multidiffusé |
| [`s30e11`](data/episodes/s30e11.json) | 2020-05-16 ([episode reference](https://fr.wikipedia.org/wiki/Le_Petit_Soldat_de_plomb_(Les_Simpson))) | [2020-05-16, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_977975.015/le-petit-soldat-de-plomb) | Multidiffusé |
| [`s30e12`](data/episodes/s30e12.json) | 2020-05-16 ([episode reference](https://fr.wikipedia.org/wiki/La_Fille_dans_le_bus)) | [2020-05-16, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_977975.016/la-fille-dans-le-bus) | Multidiffusé |
| [`s30e13`](data/episodes/s30e13.json) | 2020-05-23 ([episode reference](https://fr.wikipedia.org/wiki/Je_sais_danser_en_gros)) | [2020-05-23, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_978980.015/je-sais-danser-en-gros) | Multidiffusé |
| [`s30e14`](data/episodes/s30e14.json) | 2020-05-23 ([episode reference](https://fr.wikipedia.org/wiki/Le_clown_reste_sur_la_photo)) | [2020-05-23, W9](https://catalogue.ina.fr/doc/TV-RADIO/SA_978980.016/le-clown-reste-sur-la-photo) | Multidiffusé |

</details>

### France television notice with no recorded France date

- **Record:** [`s04e02`](data/episodes/s04e02.json) has no dated France release. INA lists [Un tramway nommé Marge on Canal+, 2005-03-10](https://catalogue.ina.fr/doc/TV-RADIO/TV_2792358.001/un-tramway-nomme-marge-a-street-car-named-marge) as `Crypté première diffusion`.
- **Next step:** Verify the context of that label and check older Canal+ schedules. The notice attests a broadcast in 2005. The first France broadcast date remains open.

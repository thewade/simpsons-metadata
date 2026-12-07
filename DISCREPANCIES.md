# Metadata discrepancies

Record conflicts found during source review here, including unresolved leads and
the evidence needed to settle them. A difference between sources does not by
itself establish which value should be published. Entries below were checked
on 2026-11-30; they remain open unless marked resolved.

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

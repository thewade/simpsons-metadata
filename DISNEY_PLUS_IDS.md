# Disney+ content ID sources

## Season 38 matches checked December 6, 2026

The signed-in Canadian Disney+ account listed nine items in its `Season 38`
group, also visible on [Disney+'s series page](https://www.disneyplus.com/browse/entity-c88bb35c-880b-437e-9187-ab59b52df1a2).
Each had the same episode number and English title as the API's aired
order record, so the importer added its content ID and observed catalog and
track fields to `s38e01`–`s38e09`:

| Record | Disney+ item |
| --- | --- |
| `s38e01` | [The Children's Book Job](https://www.disneyplus.com/play/95f4ba63-c9ed-4490-8303-e29853cd2a1a) |
| `s38e02` | [Diary of a Chimpy Kid](https://www.disneyplus.com/play/e5a88f18-6d70-4072-bef4-c5afbddde4b6) |
| `s38e03` | [Treehouse of Horror Presents: The Revengening](https://www.disneyplus.com/play/f12b5ce6-4160-46df-857d-c6beb3e0dcff) |
| `s38e04` | [Treehouse of Horror XXXVII](https://www.disneyplus.com/play/e777c64f-f1b6-4db1-91ee-0a2617ba2e94) |
| `s38e05` | [Testing 1-2-3](https://www.disneyplus.com/play/6c3eb1a5-26f1-42de-83d0-2981179f5f2b) |
| `s38e06` | [The Kosmic Kruiser](https://www.disneyplus.com/play/33815a52-4556-40be-9c5f-5c768ad7570f) |
| `s38e07` | [Dream Scenari-Moe](https://www.disneyplus.com/play/099e5742-3dd6-4b5b-a393-db9bfd5adeb4) |
| `s38e08` | [Curb Your Expectations](https://www.disneyplus.com/play/738e4a91-90ac-404c-8e42-95c15352963e) |
| `s38e09` | [Jersey Score](https://www.disneyplus.com/play/d74b0e1c-fab7-4182-bac4-38c1cddbe977) |

`s38e10`–`s38e15` were not in that catalog group and retain no Disney+ ID.
`s03e01` also remains without an ID. A Disney+ listing or play URL is a
dated observation, not a claim of availability in every region.

## Catalog observation on December 6, 2026

`scripts-misc/disneyplus_metadata.py` used the signed-in English Disney+
catalog and playback manifests through a Canadian account. It matched 800
regular episode records to Disney+ items by the stored content ID; two pairs
share one Disney+ item, for 798 distinct items. At that time, sixteen records had no stored
content ID and were not queried: `s03e01` and `s38e01`–`s38e15`.
For each match the script recorded Disney+'s season and episode number, its
English display title, and the HLS audio and subtitle language labels.
`observed_at` records this initial observation date; later rechecks leave it
unchanged unless a provider value changes. The source for an
individual record is `https://www.disneyplus.com/play/<content_id>` using its
stored content ID. Playback language lists describe this account and date,
not enduring or worldwide availability.

For example, [Disney+'s `s09e03` item](https://www.disneyplus.com/play/384b528d-a034-4f52-b02f-1afdc37f2b85)
appeared as season 9, episode 4, while the API's canonical aired-order ID
remains `s09e03`. Across the import, 34 records had a Disney+ episode number
different from their aired-order number. The importer does not assign record
IDs from provider numbers. Its matching method and data semantics are
documented in [STREAMING.md](STREAMING.md).

The same signed-in account was used on December 6, 2026 to observe all six
full-length Disney+ exclusives, twelve Disney+ shorts, and the 2007 film, each
matched by its stored content ID. The script read exclusives from the series'
`Exclusives` group and shorts and the film from individual Disney+ entity
pages. Their provider display titles and HLS audio and subtitle language
labels were recorded. The six exclusive items were verified in the Disney+
`Exclusives` season at positions 1 through 6, matching `sdpe01` through
`sdpe06`; these provider positions are stored separately from canonical IDs.
Shorts and the film have no season or episode number. Four Disney+
short records and the announced 2027 film had no content ID to query. Each
record's source is `https://www.disneyplus.com/play/<content_id>` using the ID
stored on that record; availability reflects this account and date.

## Shorts and Yule Log added November 1, 2026

The repository owner supplied 13 French-language display titles and
`/fr-ca/play/<content_id>` links from Disney+'s French Canadian pages. Twelve
matched or added records in
`data/shorts/disney-plus/`; the hour-long Yule Log was added to `data/specials/`.
The display titles were initially stored as `titles.fr`, with subsequent
corrections from the repository owner. Five shorts now use separate canonical
`fr-CA` and `fr-FR` titles after comparison with both profile catalogs; see
[SOURCES.md](SOURCES.md#french-titles-of-disney-shorts-reviewed-2026-12-07).
The locale of a page does not establish a Quebec dub. The IDs are stored under
`streaming.disney_plus.content_id`. The API constructs locale-neutral play
links from those IDs. Four *Simpsons × Fortnite* shorts remain without Disney+
IDs because none were supplied for them.

## Exclusive episodes added November 1, 2026

Six French Canadian Disney+ play links supplied by the repository owner were
matched by title to eight production-coded parts, now represented by six
full-length exclusive episode records. The display
titles from those `/fr-ca/play/<content_id>` pages are stored as `fr-CA`;
the misencoded Noël in the supplied table was corrected. The six content IDs
are stored under `streaming.disney_plus.content_id`; the API's episode guide
builds play links from that field. The provided locale-specific URLs are not
stored separately.

`O C'mon All Ye Faithful` and `Extreme Makeover: Homer Edition` each span two
production-coded parts, and Disney+ supplied one play URL for each whole
release. Each has one `sdpe` record with both production codes and overall
numbers preserved. A maintainer-supplied screenshot of Disney+'s “Exclusives”
listing on 2026-11-30 confirms that each appears as one titled tile described
as a double-episode, with displayed runtimes of 45 and 48 minutes,
respectively. The [English episode list](https://en.wikipedia.org/wiki/List_of_The_Simpsons_episodes_%28season_21%E2%80%93present%29)
supplies the dates, production codes, and overall numbers; the
[French episode list](https://fr.wikipedia.org/wiki/Liste_des_%C3%A9pisodes_des_Simpson)
supplies available France titles. These are full-length episodes, distinct from
the Disney+ short films, and live in `data/disney-plus-episodes/`.

## Earlier content ID import

The `streaming.disney_plus.content_id` values came from the workspace copy of
[`simpsons_data.json`](../../external/simpsons_data/simpsons_data.json) at
[`colinxfleming/simpsons_data` commit `721276cad20dcafebd54d4a246187b5ee8d583aa`](https://github.com/colinxfleming/simpsons_data/tree/721276cad20dcafebd54d4a246187b5ee8d583aa).
That repository describes its dataset as scraped from SimpsonsWorld. These IDs
have not been checked against current Disney+ playback. The API stores IDs only;
the episode guide constructs `/play/` links from them as a convenience, without
asserting current or regional availability.

The import added IDs to 547 existing regular episodes and the existing movie,
then created 253 regular episode records. Existing titles, dates, production
codes, overall numbers, and legacy fields were not changed. New records contain
only their aired-order ID, required titles, overall number, and Disney+ ID.
English titles came from the external episode entries, except where an entry
combines two episodes or has a malformed title. Available France and Quebec
titles and overall numbers came from the workspace's
[`simpsons_quebec_titles.json`](../../data/titles/simpsons_quebec_titles.json).
Unknown regional titles were omitted. For `s37e12`–`s37e15`, which are beyond
that local title list, aired numbering and the corrected `s37e12` English title
were checked against the [French Wikipedia episode list](https://fr.wikipedia.org/wiki/Liste_des_%C3%A9pisodes_des_Simpson).

## Identity reconciliation

- The external season/episode positions for `s16e20`/`s16e21` and
  `s25e12`/`s25e13` are reversed relative to the API's titles. IDs were matched
  by episode title rather than assigned by position.
- One external season 28 entry covers both `s28e12` and `s28e13`; one season 33
  entry covers `s33e06` and `s33e07`. Each pair shares its source content ID.
  Subsequent season 33 entries were matched to `s33e08`–`s33e22` by title.
- The external season 36 list omitted the four Disney+ exclusive parts that
  were previously interleaved with season episodes. Its entries numbered 10–18
  now align with `s36e10`–`s36e18`; the exclusives are `sdpe01`–`sdpe03`.
- `s03e01` has the source value `not-ported-over`, so it received no ID.
  Nineteen other season 99 entries were omitted because this API requires
  verified production-code IDs for non-episode records.

## Existing data check

The external entry for `s20e14` gives March 22, 2009, while the existing API
record says March 17, 2009. The title matches, so its content ID was added; the
air date was left unchanged for separate review. Other source title variations
were not copied over existing API titles. The full API build validates the
resulting source tree.

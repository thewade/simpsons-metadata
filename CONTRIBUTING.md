# Contributing

1. Create or edit exactly one source record in the matching `data/` directory, such as `data/episodes/s01e01.json`.
   The JSON records are authoritative; the historical SQL importer is retired.
2. Use the canonical `sxxeyy` aired order for regular TV episodes, `sdpeNN` release order for full-length Disney+ exclusives, `movie-YYYY` for films, genuine production codes for Tracey Ullman shorts and commercials, and stable lowercase title slugs for Disney+ shorts and unnumbered specials. Put Disney+ exclusive episodes in `data/disney-plus-episodes/`; for a two-part release with one Disney+ page, keep both codes in `production_codes` and both source list numbers in `overall_numbers`. **Do not use TVDB's episode IDs or special order as canonical IDs.**
3. If a broadcast network assigns its own episode numbering, record the positive integer as `network_episode_number` on that release; do not change the canonical aired-order ID.
4. Put translated titles under BCP 47 language tags (`fr-CA`, not `fr_ca`). Omit unknown fields entirely.
5. Run `python3 scripts/build.py` and `python3 -m unittest discover -s tests -v` before opening a pull request.
6. In the PR description, explain the correction or addition. Git discussion and commit history are the audit trail; no `source` field is necessary.
7. By contributing, you agree that original metadata you submit is licensed under CC BY 4.0 and code you submit under MIT. Do not bulk copy metadata from providers whose terms forbid redistribution.

Validation rejects duplicate internal IDs in a dataset, duplicate external IDs or production codes across items, invalid file names/IDs, and malformed JSON. Tracey Ullman shorts and commercials need verified production codes; Disney+ shorts and unnumbered specials can be added with a stable slug when no code is known.

# Changelog

All notable changes to `scrapier-instagram-profile` are recorded here.
This project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `instagram-profile` endpoint.

### Added

- `InstagramProfile` and `AsyncInstagramProfile`, with identical surfaces.
- `profile` and `profile_page`.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-instagram-profile` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `username` for the wire's `usernames`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **Rows are camelCase on this endpoint.** Instagram's payloads are
inconsistent across the family and this client passes rows through
untouched rather than renaming keys, so what you see is what the
upstream returned.

- ``include_about`` is documented but rarely populated for a logged-out
read -- expect ``null``.

- ``latestPosts`` is embedded here, which is often enough to avoid a
second call to ``scrapier-instagram-profile-posts``.

[0.1.0]: https://github.com/devscraper-007/scrapier-instagram-profile/releases/tag/v0.1.0

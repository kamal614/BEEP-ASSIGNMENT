# Notes

- City aliases and duplicate matching were case-sensitive.
- Experience parsing chose the upper bound of a range, excluding eligible freshers.
- Normalized city keys, chose the lowest stated experience, and deduplicated case-insensitively.
- Added `search()` and a standard-library `GET /jobs` JSON endpoint, sorted newest first.
- Threw away nothing; the endpoint has no framework dependency.

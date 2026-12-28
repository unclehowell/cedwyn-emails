# Changelog

## [0.2.0] - 2026-12-28

### Added
- Classified case-email index: 2,164 entries (1,069 public-safe, 1,095 metadata-only), 1877 library email EV-1816 first, each entry linked to its catalogue record, search and classification filter, modal detail, device cache. No private text, personal data, subjects, sender names or CRM identifiers published; embedded CRM task identifiers stripped.

## [0.1.0] - 2026-10-24

### Fixed
- Add a visible, accessible stale-data warning when the embedded calendar forecast is more than 36 hours old.
- Update both the published static HTML and the source template so a future forecast rebuild preserves the warning.

### Validated
- Current embedded forecast and `forecast.json` are dated 22 October 2026 16:21 BST (51 threads / 479 events); as of 24 October, they are stale. The page now tells readers to rebuild from current request data before relying on due dates.
- No deadline dates were manually changed or represented as recalculated. The rebuild script consumes the hand-checked seed, policy table, queue and optional Gmail verification.

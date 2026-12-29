# PXD075528 — BLOCKED

`PXD075528` is held in `sandbox/PXD075528/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: `tools/build.py` `CHANNEL_RE` cannot encode TMTproD deuterated channels (`TMT127D`, `TMT128ND`/`CD`, ..., `TMT135CD`) present in 17/29 raw files (2 x 32-plex, 15 x 35-plex); `python3 -m tools build` refuses every affected file as claimed by multiple non-channel rows.
- Additional gaps: 35-plex replicate/channel maps not published; search parameters unavailable; publisher SI blocked.
- No SDRF/provenance produced; report at `annotations/PXD075528.report.md`.

## Files

- `sandbox/PXD075528/BLOCKED.md` — this note
- No SDRF was built (see reason above).

# PXD078921 — BLOCKED

`PXD078921` is held in `sandbox/PXD078921/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

**Status: BLOCKED** — no SDRF built (no `annotations/PXD078921.sdrf.tsv`, no provenance record).

## Other evidence observations / limitations

- Instrument conflict: PRIDE structured field says `LTQ Orbitrap Elite`; raw headers of all 72 non-zero raw files say Orbitrap Eclipse (64) or Exploris 480 (8), matching the paper Methods (“Exploris 480 or Orbitrap Eclipse Tribrid”). The PRIDE field is rejected for acquisition.
- Modification mass conflict in Methods: Chemical-proteomics Methods text names `TMT6plex` but gives the `+304.2071 Da` TMTpro mass; phosphoproteomics Methods names `TMT6plex` with `+229.162932 Da`; PRIDE `identifiedPTMStrings` names `TMT6plex-126`. Fig 4j reporter columns are 6-plex (126–131). TPP Methods explicitly says TMTpro 16plex. Any future annotation must record these search-setting conflicts and verify the deposited search output (none present) rather than guess.
- Cell lines/organisms: human HEK293T, Jurkat, THP-1 (M0 macrophages), MOLM-14, SH-SY5Y; mouse B16

## Files

- `sandbox/PXD078921/BLOCKED.md` — this note
- No SDRF was built (see reason above).

# PXD021424 — sandbox draft (NordicSDRF christchurch-1)

**Status:** draft in `sandbox/`; not promoted to `datasets/`.

## Open point

19 faecal samples / 38 Bruker .yep fractions mapped; per-participant RDA vs 2RDA diet arm not in paper or PRIDE → treatment factor not available

## Validation

`parse_sdrf validate-sdrf` with `--use_ols_cache_only` on ms-proteomics@1.1.0 + human@1.1.0: PASS (warnings only where noted in campaign report).

Campaign report: https://github.com/thanadol-git/NordicSDRF/blob/christchurch-1/annotations/PXD021424.report.md

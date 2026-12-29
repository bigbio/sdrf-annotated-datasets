# PXD074728 — BLOCKED

`PXD074728` is held in `sandbox/PXD074728/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

**Status:** **ANNOTATED (draft; repaired after independent review round 1 FAIL)** — Step 9.5 items 1–2 completed and independent review round 1 was recorded (`entries[1]`, FAIL: 2 important + 6 minor findings). This producer repaired all findings in `scratchpad/PXD074728/samples.tsv`/manifest, rebuilt/re-validated, and appended `entries[2]` (`revise`). Independent re-review, review-gate tracking, commit/push and PR are **pending the maintainer review**. This producer did not dispatch a reviewer, did not run `review-gate track`, did not commit/push and did not open a PR.

## 9. Uncertain values and open items / limitations (unattended mode)

1. **Optimization option letter → condition name mapping (unresolved).** `optA`–`optE` / `SP4optA`–`optE` / redo `SP4A`–`E` filenames do not map in any source to the final condition names `Original`/`NP40`/`DDMCHS`/`BeadsControl` used in Supplementary Tables S4/S7/S11 or Figure 4. After repair round 1, `characteristics[extraction protocol]` and `factor value[extraction protocol]` are `not available` on all 32 optimization TMT sets (rows 1–6400) rather than presenting a filename token as protocol identity; S11/S4/S7 give only the four condition names without a letter key. Option E appears only in Dec 2022/Feb 2023 raw sets and is absent from the final S11 sheet.
2. **`Lysate_MMV_2024_2/4/6` treatment (unresolved).** The 12 May–Jun 2024 lysate TMT sets cannot be linked to the three single lysate drug datasets listed in

## Files

- `sandbox/PXD074728/BLOCKED.md` — this note
- `sandbox/PXD074728/PXD074728.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD074728/PXD074728.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD074728/PXD074728.provenance.json` — local draft artifact, preserved for reference only

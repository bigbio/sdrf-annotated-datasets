# PXD015856 - ASH-Ski2 pull-downs (P. abyssi)

Status: draft for external review (REVIEW_PENDING_EXTERNAL); dataset is for sandbox/ (see BLOCKED.md).

- SDRF: PXD015856-ASH-Ski2.sdrf.tsv, 16 rows x 33 columns, template ms-proteomics v2.0.0.
- Not included: Flam_17.mzXML (unidentified sample, different gradient).
- Samples:
  - N-terminal His6 ASH-Ski2: nuclease Flam_02, 06; untreated Flam_04, 08.
  - C-terminal His6 ASH-Ski2: nuclease Flam_10, 14; untreated Flam_12, 16.
  - beads-only controls (nuclease state not available): odd runs Flam_01-15.
- Checks: parse_sdrf passes (same two warnings as the other file); sdrf-tools rules no finding; structure OK; reconcile no disagreement.

## How the sample map was derived (all inferred)
- Bait against control: 229-327 ASH-Ski2 spectra in even runs, 13-19 in odd runs.
- Nuclease: Rrp4 absent from Flam_02, 06, 10, 14 (Table S4: 100%); aRNase J 24% lower there (Table S4: 24.14%).
- His-tag side: the Met1-containing N-terminal peptide MLFVIRPGR occurs only in Flam_10, 12, 14, 16.

## Open items
- Control nuclease state is not available.
- Replicate numbers are ordinals in run order.
- Flam_17 needs the submitter.

# IPX0005203000 / PXD045757 — scope note (annotated, review pending)

Not blocked. This note records scope and provenance for an SDRF that is in `datasets/`;
it is not a `BLOCKED.md`.

**Dataset.** Yu et al., *Nat Commun* 2024, PMID 38296999, DOI 10.1038/s41467-024-45250-x,
PMC10830565. Anti-GFP co-IP IP-MS from 14-day-old Arabidopsis seedlings (1/2 MS, short day);
Q Exactive HF, DDA Top20, HCD 27 NCE, 105-min single-shot; PD 2.4.1.15 / SEQUEST HT against
TAIR10+GFP. 1 subproject (`IPX0005203001`), 14 Thermo `.raw` (18.2 GB) + 14 `.mzTab`.

**In scope.** 14 rows x 39 columns, one row per deposited raw.
`datasets/IPX0005203000/IPX0005203000.sdrf.tsv`
(sha256 LF `af8f3999ddd14c0877b459f584a4178c10caf1aff6deb505058110cda30b89ea`),
plus `IPX0005203000.evidence.json` and `IPX0005203000.validation.txt` beside it.

**Out of scope / limits.**
- PRIDE v3 REST 404 for PXD045757 (iProX-only); record from iProX JSON + ProteomeCentral PROXI.
- Only 4 of 14 raws were read (host throttles ~10 KiB/s per connection); all four show the same
  method, and the ten unopened runs sit in the same three acquisition batches.
- The deposited `.mzTab` internal `ms_run` locations name different internal raw names
  (`BRIP3-GFP_bio3.raw`, `5G5.raw`, `WT-IP2.raw`, `WT-IP1.raw`): files were renamed at deposit,
  so per-file attribution beyond the deposited stem pairing is not provable.
- `characteristics[genotype]` is outside `plants@1.1.0` + `ms-proteomics@1.1.0`; kept for the
  construct x background design, documented in the report and evidence manifest.

**Not touched.** No other accession; no commit/add/checkout in `D:\github\sdrf-annotated-datasets`.
Review is not done here: the orchestrator dispatches a fresh independent reviewer.

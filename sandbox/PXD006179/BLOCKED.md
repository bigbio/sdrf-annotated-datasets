# PXD006179: BLOCKED

Reason: no-channel-map. The study is one iTRAQ 8-plex (reporters 113-119 and 121) of four control and four TGF-beta1-treated HMEC-1 samples, but no source read states which reporter carries which condition or sample.

Unblock: the submitter (or corresponding author) states the control or TGF-beta1 assignment, and the sample replicate, for each reporter 113, 114, 115, 116, 117, 118, 119 and 121.

## Checked
- PRIDE record: gives only "four controls and four samples after TGF-beta1 treatment".
- File list: 18 raw files; per-run MGF, mzIdentML (.xml.gz), generated mzTab and PRIDE MGF; P02new.itraq. No design or sample sheet by name.
- Publication (doi:10.4172/JPB.1000447, full PDF, 10 pages): says only that digests were labeled with "another iTRAQ Reagent (113-121)"; no channel table. Publisher page: no supplement link found. Europe PMC: no record. figshare search: no hit.
- P02new.itraq: PSM-level reporter intensities and assignments; no group header or condition words.
- mzIdentML of run 01: samples are named only Sample_113 ... Sample_121. mzTab of run 01: no assay or study-variable metadata. First 20 kB of the run 01 MGF: no channel legend.
- Raw headers (first 300 kB of runs 01 and 18): no sample or channel description.

Reporter intensities and the paper's treated/control protein ratios were not used to guess the assignment.

## Also to resolve when unblocked
- Instrument: PRIDE and the paper say Orbitrap Velos; the raw headers of runs 01 and 18 say Q Exactive.
- TGF-beta1 exposure for the proteomics samples: PRIDE says 30 hours, the paper's Methods say 24 hours.
- The paper describes 18 IPG-strip fractions, matching the 18 raw files.
- Search (paper and run 01 outputs): semitrypsin, 6 ppm, 0.05 Da, iTRAQ8plex, MMTS on Cys per the paper, Oxidation (M); the run 01 mzTab also lists variable iTRAQ8plex on Y.

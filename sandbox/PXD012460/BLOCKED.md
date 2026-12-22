# PXD012460 - BLOCKED (21 of 49 raw files)

**Project:** human pancreatic extracellular matrix, native and decellularized
**Publication:** doi:10.1021/acs.jproteome.9b00241 (PMC7024561)

28 raw files are annotated in `datasets/PXD012460 (PXD012460-LFQ)` (20) and `datasets/PXD012460 (PXD012460-preparation)` (8).

## DiLeu series (20 raw files, `*_SCX.raw`)

**Reason:** the sample map is known, but the channels cannot be written in a form that passes validation.

- Table S2 of the paper (pr9b00241_si_003.xlsx) gives the channel map: 115a=8U, 116a=10U, 116c=12U, 117a=13U, 117c=14U, 115b=8F, 116b=10F, 117b=12F, 118a=13F, 118b=14F (U native, F decellularized).
- `parse_sdrf validate-sdrf` exits 1 on `comment[label]` only. It accepts terms of the PRIDE ontology, which has no DiLeu channels. Tried: `DiLeu115a`; `NT=DiLeu reagent 115;AC=MS:1002779`; `NT=DiLeu reagent;AC=MS:1002778`. The MS terms also do not tell 115a from 115b.
- `parse_sdrf convert-openms` exits 1 as well (label not recognised).
- A draft is in this folder: `PXD012460-DiLeu.sdrf.tsv` (200 rows, 10 samples, 10 SCX fractions, 2 runs) with `PXD012460-DiLeu.evidence.json`. All other checks pass.
- The submitters do not state that file numbers 12 to 21 are fractions 1 to 10 in this order; this is inferred.

**What would unblock it:** ontology terms for the DiLeu 12-plex channels that the validator accepts.

## 2017_0523_17F_fasp_3.raw

**Reason:** the deposited file seems to hold no data. The header and all 12 samples of 64 KiB across the file contain only zero bytes.
https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/06/PXD012460/2017_0523_17F_fasp_3.raw

**What would unblock it:** a new upload by the submitters. It is replicate 3 of the FASP preparation (Fasp_3 in summary.txt).

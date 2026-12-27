# PXD065696 - BLOCKED

## Reason

The deposit holds 52 Thermo `.raw` files from three experiments. 40 of them can be mapped to samples.
The other 12 (`VOT20-*.raw`) cannot, so a complete SDRF cannot be written without inventing sample identities.

The 12 `VOT20-*` runs are, by instrument, date and search output (`VOTmzTab.mzTab`), a separate 90 min
LTQ Orbitrap Velos experiment. The PRIDE sample processing protocol appears to describe it: FLAG-GndA
overexpressed in E. coli BL21(DE3) at 37 and 45 degrees C, anti-FLAG pulldown, uninduced negative controls,
entire gel lanes or lanes cut into 3 molecular-weight sections. The publication does not describe this
experiment. No source read states, for any run, the temperature, induced or uninduced state, gel section,
or which runs belong to the same sample. The assignment of these 12 files to that protocol paragraph is
itself an inference.

## What was checked

- PRIDE project record and full file list.
- Publication full text: PMID 42975163, PMC13747192, DOI 10.1021/acs.biochem.6c00391 (read through NCBI efetch).
  Europe PMC full-text XML returned HTTP 500; Europe PMC supplementaryFiles reports the article is not open access.
- Supporting Information PDF, from the ACS figshare deposit (https://doi.org/10.1021/acs.biochem.6c00391.s001).
  The publisher link returned HTTP 403 and was not retried.
- `VOTmzTab.mzTab`: lists the 12 run names only, with no study variables or sample labels. No FLAG-tag
  peptide was found among its PSMs.
- Raw-file headers of all 12 runs: sample IDs `Jm1` to `Jm12` and autosampler positions, with no condition,
  induction state or section.
- No existing SDRF or other mention of PXD065696 or PMID 42975163 was found in `datasets/` or `sandbox/` of the
  community repository checkout. The automated curated-dataset lookup failed (truncated GitHub listing).

Header sample IDs of the unmapped runs:

| file | sample ID | file | sample ID |
|---|---|---|---|
| VOT20-0752.raw | Jm1 | VOT20-0761.raw | Jm7 |
| VOT20-0755.raw | Jm2 | VOT20-0764.raw | Jm8 |
| VOT20-0758.raw | Jm3 | VOT20-0767.raw | Jm9 |
| VOT20-0751.raw | Jm4 | VOT20-0760.raw | Jm10 |
| VOT20-0754.raw | Jm5 | VOT20-0763.raw | Jm11 |
| VOT20-0757.raw | Jm6 | VOT20-0766.raw | Jm12 |

## What would unblock it

A run sheet from the submitters that gives, for each of `Jm1` to `Jm12`: temperature, induced or uninduced,
gel section (or whole lane), and biological sample or replicate. Alternatively, a maintainer decision to accept
an SDRF limited to the 40 published runs below.

## What is already established for the other 40 runs

Organism Escherichia coli K-12 (strain background MG1655 per the publication).

### A. Anti-FLAG co-IP of endogenous SPA-GndA (16 runs)

Strain GndASPA (SPA-GndA, delta6PGD, deltatolC). Q Exactive Plus (raw headers; the PRIDE record says Q Exactive),
125 min method, top 20 DDA, HCD NCE 28, MS1 70,000 and MS2 17,500 resolution. n = 4 per arm (Figure 4).

| files | temperature | arm |
|---|---|---|
| `*_SJM127_37_1..4.raw` | 37 C | anti-FLAG IP |
| `*_3xFLAG-coIP_37_1..4.raw` | 37 C | 3xFLAG-peptide-blocked bead control (inferred from file label and protocol) |
| `*_SJM127_45_1..4.raw` | 45 C | anti-FLAG IP |
| `*_3xFLAG-coIP_1..4.raw` | 45 C (inferred: no temperature in the name) | 3xFLAG-peptide-blocked bead control (inferred) |

Open points: the two "inferred" assignments above were not verified from spectral content. The publication states
whole-lane gel digestion for these samples.

### B. 6PGD label-free quantification in total lysates (24 runs)

Orbitrap Eclipse (raw headers), Vanquish Neo, 120 min, DDA with HCD (30% collision energy per the publication),
trypsin, DTT reduction, iodoacetamide alkylation, grown at 37 C to OD600 0.6. n = 4 per strain (Figure 2F).
The publication does not say whether these replicates are biological.

| files | strain (Supporting Table S2) |
|---|---|
| `deltaTolC_*` (first file is `deltaTolC_1_20260402105813.raw`) | deltatolC (control) |
| `GndaSCA_1..4` | deltaGndA-SCA, 6PGD-FLAG, deltatolC |
| `deltaGndaS116C1..4` | file names say S116C; the publication and Table S2 say S116L |
| `deltaGndaA117V1..4` | deltaGndA, 6PGD-FLAG (A117V), deltatolC |
| `6PGDA148V1..4` | 6PGD-FLAG (A148V), deltatolC |
| `delta6PGD_1..4` | delta6PGD, FLAG-GndA, deltatolC |

The S116C / S116L disagreement needs confirmation from the submitters.

### Search settings (mzTab headers)

Fixed carbamidomethyl (C); variable oxidation (M) and protein N-terminal acetylation. MaxQuant 1.6.8.0
(experiment A), 2.8.0.0 (experiment B), 2.0.2.0 (`VOT20` runs). Mass tolerances are not reported in the
sources read.

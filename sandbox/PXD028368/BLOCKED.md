# PXD028368 - BLOCKED (many samples bundled per deposited archive; released-glycan study)

## What is established
- PRIDE: "Profiling of IgG N-glycome in gastric cancer by MALDI-TOF-MS". Human serum IgG, PNGase F released N-glycans, methylamidated, MALDI-TOF MS. No peptides or proteins are measured: this is glycomics, not proteomics.
- Publication: PMID 39920693, DOI 10.1186/s12885-025-13616-z. The same paper reports subclass-specific glycopeptides by nanoLC-MS/MS, deposited separately as PXD027475.
- Deposit: 11 files. The four files of category RAW are RAR archives (Normal, Benign, Cancer, QualityControl); the other seven are text result tables. No vendor raw spectra are listed.
- The archives hold 414 text peak lists: Cancer 168 (56 sample IDs x 3), Normal 144 (48 x 3), Benign 75 (25 x 3), QualityControl 27 (9 day/test sets x 3). See spectra-map.tsv. The paper says each purified sample was analysed in triplicate (spotted in triplicate).
- Sample ID and group can therefore be read from the archive member names. They cannot be written into an SDRF, because no deposited file corresponds to one sample or one acquisition.

## Disagreements noted
- Healthy controls: the paper reports 30 (discovery) + 30 (validation); Normal.rar holds 48 sample IDs. Benign (25) and cancer (20 + 36 = 56) match.
- Instrument: PRIDE lists 4800 Proteomics Analyzer; the paper says 5800 MALDI-MS; the peak-list titles inspected read "4700 Reflector".

## Not read
- Supplementary file (Table S1, cohort characteristics): Europe PMC supplementaryFiles returned HTTP 500 and the publisher link HTTP 503.

Reason: The deposited data files are four archives, each bundling the spectra of many different subjects (or QC runs), so comment[data file] cannot identify the data of one sample; in addition the study is released-N-glycan profiling, outside MS proteomics.

Unblock: The submitter deposits one file (or one archive) per spectrum or per sample, preferably the raw spectra, and a curator decides that released-glycan data belong in this corpus. The glycopeptide companion PXD027475 is a separate candidate for annotation.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD028368
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD028368/
- https://doi.org/10.1186/s12885-025-13616-z (PMC11806667)
- https://www.ebi.ac.uk/pride/archive/projects/PXD027475

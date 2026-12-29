# PXD042469: BLOCKED (no run-to-sample mapping)

## Reason
No public source says which sample any raw file came from. The deposited files are named only
`FL1432_MSQ2289_20220211_GLiu_DIA_S<n>.raw`. The clone, the cytotoxic / non-cytotoxic status
(the study's comparison) and the replicate cannot be assigned to any of the 36 runs.

The counts also do not reconcile:

| Source | Count |
| --- | --- |
| Paper (Methods and reporting summary) | 3 cytotoxic + 3 non-cytotoxic S866-880 CD4+ T cell clones, three replicates each (18 samples expected) |
| PRIDE file list | 36 raw files: S1-S3 and S10-S42 |
| Deposited `report.pg_matrix.tsv` | 42 runs: S1-S42 (S4-S9 are not deposited; the record is a PARTIAL submission) |

So an assumption such as "consecutive S numbers are replicates of one clone" has no basis, and it is
not known what the other runs are.

## Evidence checked
- PRIDE project record, file list, public FTP directory and `report.pg_matrix.tsv`
  (column headers are raw file paths only):
  https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/08/PXD042469/
- Publication: Liu et al., Nat Commun 2025, PMID 41034205, doi:10.1038/s41467-025-63711-9 (PMC12489100),
  full text and Fig. 6 (protein-level panel 6j shows group values without run or clone labels).
- Supplementary files from the PMC Open Access dataset: Supplementary Information, Supplementary Data 1-2,
  Source Data, reporting summary and the other supplementary PDFs. A text search found no proteomics
  sample sheet or S-number key, and the Source Data workbook has no proteomics sheet.
- ArrayExpress E-MTAB-14933, linked from the record: its description is single-cell RNA-seq, not the proteomics samples.
- Raw file headers (first 3 MB of all 36 deposited files): no sample name or comment naming a clone;
  only the file name and autosampler position.
- No study with this PMID or DOI is in `datasets/` or `sandbox/`.

## What would unblock it
A table from the submitters or authors giving, for each of S1-S42 (at least the 36 deposited runs):
clone ID, cytotoxic status, replicate number and replicate type (biological or technical), and what
the samples beyond the 18 described are. Depositing S4-S9, or stating why they are withheld, would also help.

## Technical notes for a later annotation
- Organism Homo sapiens; spike S866-880-specific CD4+ T cell clones expanded from PBMC (per the paper,
  for the 18 described samples only).
- Orbitrap Fusion Lumos, DIA, label free; trypsin; 10 mM DTT, 40 mM iodoacetamide.
- DIA-NN 8.0: carbamidomethyl C fixed, oxidation M variable, N-terminal Met excision, 1 missed cleavage.
  Precursor and fragment tolerances are not reported.
- All 36 raw headers name the method `DIA_40seg_Biogn_1h_Trap50_OT120k_tMS30k_2`. This supports the
  paper's 60 min gradient over the 120 min stated in the PRIDE sample processing protocol.
- MS1 120k, MS2 30k, HCD 30% NCE (PRIDE protocol and paper).

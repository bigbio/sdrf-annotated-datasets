# PXD068128: blocked (DIA run to participant group map not public)

Plasma proteomics in type 1 diabetes (T1D), with and without insulin resistance (IR), against healthy controls.
No SDRF was written.

## Reason

The study has 60 participants in three groups of 20 (healthy control, T1D without IR, T1D with IR) and the
deposit has 60 DIA runs named `250305_Jordan<nn>_diabetes_DIA_<A|B><nn>.raw`. Neither `Jordan<nn>` nor
`A<nn>`/`B<nn>` encodes a group, and no public source found links a run or code to a group. The compared
variable (disease, IR status) therefore cannot be assigned to any of the DIA samples without inventing it.

Only the 36 DDA library files name a group: `250326_Jordan_X_double_diabetes_*`, `..._Y_type1_diabetes_*`
and `..._Z_control_diabetes_*` (12 fractions each). They are pooled material for the spectral library, not
the quantified samples. An SDRF of those alone, or of 60 DIA samples without disease, would not describe
the study, so no partial file is kept.

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD068128 (evidence/pride.json, evidence/files.json).
- Publication, open-access full text: https://europepmc.org/articles/PMC7619632 (doi 10.1055/a-2873-8027).
  Only cohort-level demographics (Table 1); Data Availability names PXD068128 only.
- Supplement from https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7619632/supplementaryFiles
  (Tables S1-S5, Figure S1, main figures): no per-participant table. Figure S1B labels one run code, A06,
  as an outlier in the IR contrast; it gives no map for the runs.
- Deposited `plasma_pg_matrix.tsv.gz`: columns are the 60 DIA raw file names, with no group annotation.
- Raw-file headers (first 256 KiB of 57 of the 60 DIA runs; 3 lost to connection resets): no group, sample
  type or disease text found. Vial positions are recorded, but position is not a documented group key.
- Web search for a linked code or data repository: none found.

Group assignment was not inferred from protein abundances, run order, file-name codes or vial positions.

## What would unblock it

A table from the authors (or a deposit update) giving, for each DIA raw file, the group
(control, T1D IR-, T1D IR+), ideally with age and sex per participant. Also useful:

- Confirmation that `Jordan46` in both `..._A03.raw` and `..._B29.raw` is two participants (or which number is wrong).
- Whether `Y_type1_diabetes` is the T1D-without-IR pool and `X_double_diabetes` the T1D-with-IR pool.

## Points to settle when annotating

- Anticoagulant: the paper says citrated plasma, the PRIDE record says EDTA.
- Preparation: PRIDE gives 30 ug protein, 5 mM iodoacetamide, 10 mM DTT; the paper gives 50 ug, 10 mM, 20 mM.
- Library: the text describes 25 fraction pools of one pooled sample; the deposit has 3 x 12 group-named files.
- PRIDE lists a carbamoylated residue as PTM; both protocol texts describe carbamidomethylation.

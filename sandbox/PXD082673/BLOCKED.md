# PXD082673: BLOCKED

Targeting neurofibrosis enhances GLP-1RA efficacy in metabolic disease (mouse plasma, DIA).

## Reason

No public source checked says which mouse, strain, treatment group, dose, time point or
responder class any of the 80 deposited runs belongs to. The runs are named only
`0109205_DH_SM_Tirzepatide_Plasma_<number>.wiff` (2304-2384, without 2321).

- The run-to-sample map cannot be established. It is unknown whether the 80 runs are 80 animals,
  repeated time points of fewer animals, or include repeated preparations or injections.
  Biological replicates and any factor value therefore cannot be assigned.
- The record mentions obese inbred and Diversity Outbred (DOz) mice, and the keywords include
  tirzepatide and Diversity outbred. Neither links a strain or a treatment to a run.
- A file with one anonymous source per run would have no design and would assert that each run is a
  distinct sample, which is not shown.

## Evidence checked

- PRIDE project record and file list (80 raw runs). No publication or DOI is linked, and no sample
  sheet or design file is listed.
- Deposited DIA-NN log: it searched 90 runs, the 80 deposited ones plus
  `..._Plasma_BL1.wiff` to `..._Plasma_BL10.wiff`, which are not in the PRIDE file list. "BL" may mean
  baseline or blank; nothing checked says which. The log names no sample groups.
- Deposited `stats.tsv`: per-run identification statistics only.
- `.wiff` headers of runs 2304 and 2344: the sample name equals the file name; instrument, LC method,
  drawer, plate type and a number (11 and 50) are recorded, but no group or animal identifier.
- Europe PMC (accession and title-term queries, including preprints) and a web search: no
  publication or preprint full text found. The abstract is mirrored on OmicsDI.
- `datasets/` and `sandbox/` of the repository: no existing annotation or duplicate study found by
  accession or title.

## What would unblock it

A table from the submitters giving, for each run: animal ID, strain or stock, sex, age, diet,
treatment (drug, dose, duration, AAV or vehicle), collection time point, responder class if used, and
any pooled, QC or repeated samples. Also: what the BL1-BL10 runs are, and whether they will be
deposited. A publication or supplement with that table would do the same.

## Technical values already established (for a later annotation)

- Organism: Mus musculus. Organism part: blood plasma (EDTA, tail vein).
- Acquisition: ZenoSWATH DIA on a ZenoTOF 7600+, label-free.
- LC: Shimadzu Nexera, 2.1 x 50 mm Poroshell 120 EC-C18. The header gradient of the two runs read is
  3-42% B by 6.4 min, then a wash, 7.9 min in total (method name "ZenoSWATH_8min"). This agrees with
  the protocol's 6.5 min 3-42% gradient.
- Digestion: Lys-C plus trypsin. Reduction/alkylation: TCEP and chloroacetamide.
- Search (DIA-NN 1.8 log): carbamidomethyl (C) fixed, no variable modification set, N-terminal Met
  excision, cleavage at K and R, 1 missed cleavage, 1% precursor FDR. Mass accuracies were optimised
  automatically, not set.

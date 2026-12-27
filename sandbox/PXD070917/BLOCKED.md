# PXD070917: BLOCKED

## Reason
The run-to-group mapping cannot be established. The study compares plasma extracellular vesicles from
wild-type (WT) and adiponectin-knockout (KO) mice on chow or high-fat diet (2 x 2 design). The 8 deposited
runs are labelled only S1 to S8. No source found says which genotype and diet each one is, how many animals
each represents, whether they were pooled, or whether any pair are technical rather than biological replicates.
No SDRF was built.

## Evidence consulted
- PRIDE record and file list: groups are described, but not mapped to S1-S8.
- The publication listed on PRIDE (PMID 37025182, PMC10071009) is an unrelated 2023 review.
- Europe PMC (including preprints) and Crossref title searches: no paper or preprint of this study was found.
- A related paper from a plasma EV study of adiponectin-deficient mice (PMID 41656969, lipidomics) has no
  map for these runs.
- Deposited report.pg_matrix.tsv: column headers are the run paths only.
- SampleInfo.xml inside each of the 8 .d.zip archives: SampleID repeats the file name, Description is empty,
  vial positions are S1-A1 to S1-A8. HyStarMetadata.xml of S1 showed no group label in a keyword search.

## Not used to assign groups
Mouse Adipoq in the protein matrix is absent in S2 and S3, low in S1 and S4, and much higher in S5 to S8.
This would fit S1-S4 being KO, but it is an inference from results, not a sample record, and says nothing
about diet. Vial order and S-numbers were not used either.

## What would unblock it
A table from the submitters giving, for each of S1 to S8: genotype, diet, animal or pool identity (with the
number of animals per pool), sex and age; or the published paper or supplement containing that table.

## Facts ready for a later annotation
- Organism of the deposited runs: Mus musculus (plasma EVs). The PRIDE "Homo sapiens" entry matches the human
  search database; the record's recipient cells (L6) have no run in this deposit.
- Acquisition: timsTOF HT, dia-PASEF, Evosep One 30 SPD, EV1137 column; method name
  "dia-PASEF - plasma EVs py-diAID method.m".
- Preparation and search (PRIDE protocols): S-Trap, TCEP, iodoacetamide, DIA-NN 2.0.

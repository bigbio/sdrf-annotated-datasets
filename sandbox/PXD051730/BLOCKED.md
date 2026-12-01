# PXD051730 — sample key needed

The eight-row draft at `annotations/evidence/PXD051730/draft.tsv` matches all eight accession-bound PRIDE RAW files, and structural and ontology validation passed. Independent review failed (`annotations/PXD051730.review.json`, hash `0a272fc7905c72e5bcc7a279e4db6b905f0b0a7ba8f977131d0effde960357b0`) because the sample-level design cannot be verified:

1. The `1-1` and `2-1` filename codes do not establish which runs are independent biological sources or technical repeats.
2. The `Mock` and `Rnase` file labels identify distinct control groups, but the PRIDE project and published paper do not define their sample-level treatments or how they relate to the other runs.

Needed to resume: a depositor sample sheet or methods supplement mapping each RAW file to biological source, repeat type, and control/pulldown treatment. The [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD051730) and [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11995268/) provide the available study-level evidence.

The draft is retained for correction, not counted as an approved annotation.

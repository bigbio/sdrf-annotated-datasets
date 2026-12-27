# PXD011434 - BLOCKED

**Project:** Glomerular and tubule OST48 Podocin-Cre SWATH (Mus musculus, kidney cortex fractions, TripleTOF 5600).
**Publication:** Zhuang et al., Endocrinol Diabetes Metab 2021, 4(3):e00278, https://doi.org/10.1002/edm2.278 (PMC8279619).

## What the deposit establishes
- 50 `.wiff` runs (with `.wiff.scan`), PARTIAL submission: 8 IDA and 42 SWATH runs.
- File names give an animal code (`12_01` ... `12_22`, without `12_07`) and the fraction (`G` glomeruli, `PTC` tubules).
- The other deposited files are a ProteinPilot `.group` and a PeakView `.swath` session.

## Why no SDRF is proposed
The study is a 2 x 2 design (wild type or DDOST+/- Pod-Cre, with or without streptozotocin diabetes), and nothing
read says which animal code belongs to which of the four groups. An SDRF without genotype and diabetes status
would drop the only comparison; assigning them from run order or numbering would be a guess.

## What was checked
- PRIDE record and file list.
- Full text of the article (Methods, Results, figure legends) and its Word supplement (figure legends only, no sample table).
  The supplementary figure images and videos were not examined.
- PeakView `.swath` session: it lists the SWATH sample files; a text search for genotype and diabetes words found no grouping.
- `.wiff` headers of one SWATH and one IDA run: no group annotation found.
- One web search for a preprint or another copy of the sample table.
- Not read: the 468 MB ProteinPilot `.group` file.

## What would unblock it
A table from the submitters mapping `12_01` ... `12_22` to genotype (DDOST+/- Pod-Cre or wild type) and treatment
(streptozotocin or citrate buffer).

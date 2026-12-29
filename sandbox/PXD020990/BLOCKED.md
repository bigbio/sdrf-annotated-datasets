# PXD020990 - BLOCKED: TMT channel-to-sample map missing

**Study:** Hypoxia TMT Proteomics on Pancreatic Cancer Cell Lines (Hollinshead et al., Cell Rep 2020, PMID 33027658, PMC7573785).

## What the deposit contains
- 24 raw files (JM03943.raw to JM03966.raw), one TMT10 plex in 24 basic pH reversed-phase fractions. The sample names in the raw headers are `jdm_vinay_f1` to `jdm_vinay_f24`, in file order.
- 24 mzIdentML files, one per raw file. No sample sheet, no quantification table.

## What is documented
PRIDE description: MIA PaCa-2 and Pa-Tu 8988T cells, 24 h in normoxia (20% oxygen, 2 replicates per line) or hypoxia (0.1% oxygen, 3 replicates per line). That is 10 samples for 10 channels, but no source says which sample is in which channel.

## What was checked
| Source | Result |
|---|---|
| Paper full text, https://pmc.ncbi.nlm.nih.gov/articles/PMC7573785/ | Methods name the TMT10 reagent and a 1:1 mix of ten samples; no channels |
| Supplement, https://pmc-oa-opendata.s3.amazonaws.com/PMC7573785.1/NIHMS1635588-supplement-1.pdf | text search: no mention of TMT, proteomics or channels |
| PRIDE record and file list, https://www.ebi.ac.uk/pride/archive/projects/PXD020990 | no design or quantification file |
| mzIdentML, https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/10/PXD020990/316267_JM03950Hypoxia_TMT10Hypoxia_TMT10.mzIdentML (one of 24 read in full) | peptide identifications only; no sample element, no reporter ion values |
| Raw file headers (first 1.5 MB of all 24) | sample name gives the fraction number only |

Zenodo and figshare were not ruled out: Zenodo did not respond, and the figshare search returned only unrelated hits.

## What would unblock it
A table of the ten channels (126 to 131) with cell line, oxygen level and replicate, from the authors.

# PXD039158 - BLOCKED: TMT channel-to-sample map missing

**Study:** MuRF1 deletion and pancreatic cancer cachexia, mouse tibialis anterior, TMT proteome dataset (Neyroud et al., Commun Biol 2023, PMID 37179425, PMC10183033).

## What the deposit contains
- 24 raw files, `210128_32665_AS_F.raw` to `210128_32676_AS_F.raw` and `210201_32696_AS_F.raw` to `210201_32707_AS_F.raw`, and 24 Comet pepXML files. There is no sample sheet and no quantification table.
- The raw headers give the original file names `012721_UFla_total_1` to `012721_UFla_total_24` in the order of the run numbers. This fits the 24 basic reversed-phase fractions of one plex. The headers name no channels or samples.

## What is documented
- One TMT 10-plex, 24 concatenated fractions, MS3 quantification on an Orbitrap Fusion Lumos. For each group 3-6 muscles were pooled.
- Ten groups: WT sham, WT KPC day 8, 10, 12, 14 and 16; MuRF1-/- sham, MuRF1-/- KPC day 12, 16 and endpoint (day 35-36). Ten groups fit ten channels, but no source says which group has which channel.

## What was checked
| Source | Result |
|---|---|
| Paper full text, https://pmc.ncbi.nlm.nih.gov/articles/PMC10183033/ | groups, pooling, "TMT 10plex"; no channels |
| Supplement (3 PDF, 5 XLSX, reporting summary), https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10183033/supplementaryFiles | pathway results, fold changes for 90 proteins, figure source data; no channels |
| Preprint supplement (4 XLSX), https://www.researchsquare.com/article/rs-2524562/v1 | same tables; no channels |
| PRIDE record and file list, https://www.ebi.ac.uk/pride/archive/projects/PXD039158 | no design or quantification file |
| pepXML, https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/05/PXD039158/2135_210128_32665_AS_F.pep.xml (start of one of 24) | peptide identifications and search settings; no reporter intensities, no channels |
| Raw file headers (first 1.5 MB of all 24) | fraction numbers only |

`sdrf-tools channel-evidence PXD039158` did not finish within its time limit, so it gives no result. A comparison of reporter intensities from the raw files with the published fold changes might recover the order. It was not done, and it would be an inference, not a documented map.

## What would unblock it
A table of the ten channels (126 to 131) with genotype, sham or KPC, and day, from the authors or Cell Signaling Technology.

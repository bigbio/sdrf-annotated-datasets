# PXD039151 - BLOCKED: file-to-sample map missing

**Study:** MuRF1 deletion and pancreatic cancer cachexia, mouse tibialis anterior, K-epsilon-GG ubiquitin remnant dataset (Neyroud et al., Commun Biol 2023, PMID 37179425, PMC10183033).

## What the deposit contains
- 20 raw files, `210204_32616_as_F.raw` to `210204_32635_as_F.raw`, and 20 Comet pepXML files. The names carry only a running number. There is no sample sheet and no quantification table.
- The raw headers of 19 files give no sample description. They give the vial positions E2 to E8 and F1 to F3, two consecutive runs per vial (32617 in E2, 32618 and 32619 in E3, up to 32634 and 32635 in F3). This suggests ten samples injected twice, but no source says so.
- `210204_32616_as_F.raw` looks damaged: the first 1.5 MB and five 50 kB blocks spread over the file (178 MB) contain only zero bytes. The rest of the file was not read.

## What is documented
- Label-free LC-MS/MS on an Orbitrap Fusion Lumos after K-epsilon-GG enrichment. For each group 3-6 muscles were pooled.
- Ten groups (Supplementary Data 1): WT sham, WT KPC day 8, 10, 12, 14 and 16; MuRF1-/- sham, MuRF1-/- KPC day 12, 16 and 35-36.
- No source links a file number, a vial or an injection to one of these groups. Ten vials and ten groups match in number, but that does not give the order.

## What was checked
| Source | Result |
|---|---|
| Paper full text, https://pmc.ncbi.nlm.nih.gov/articles/PMC10183033/ | groups and pooling; no file or run names |
| Supplement (3 PDF, 5 XLSX, reporting summary), https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10183033/supplementaryFiles | fold changes per site and group; no run names |
| Preprint supplement (4 XLSX), https://www.researchsquare.com/article/rs-2524562/v1 | same tables; no run names |
| PRIDE record and file list, https://www.ebi.ac.uk/pride/archive/projects/PXD039151 | no design or quantification file |
| pepXML, https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/05/PXD039151/35135_210204_32616_as_F.pep.xml (start of one of 20) | peptide identifications and search settings; no samples, no intensities |
| Raw file headers (first 1.5 MB of all 20) | vial positions only |

A comparison of site intensities from the raw files (3.7 GB) with the published fold changes might recover the order. It was not done, and it would be an inference, not a documented map.

## What would unblock it
A table of the 20 run numbers (32616 to 32635) with genotype, sham or KPC, day and injection number, from the authors or Cell Signaling Technology.

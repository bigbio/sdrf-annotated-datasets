# IPX0006040000 (PXD040645) — BLOCKED

- iProX: IPX0006040000 — https://www.iprox.cn/page/project.html?id=IPX0006040000
- ProteomeXchange: PXD040645 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD040645
- Publication: PMID 38128647 / doi:10.1016/j.mcpro.2023.100703 (PMC10835320)

## Status

**BLOCKED — no SDRF generated.** Most of the design is now resolved from the deposited MaxQuant
outputs, but the cell-line-to-run-series binding and the IP versus IgG letters are not.

## Dataset

MAGE-D2 in triple-negative breast cancer. Three subprojects: label-free proteomics after MAGE-D2
knockdown (60 runs), IP-MS (6 runs), crosslink MS (3 runs); Orbitrap Fusion Lumos/Fusion,
MaxQuant 1.6.3.3, pLink2.0.

## What is resolved

The 60 label-free runs form six letters (A-F) x two five-run numeric series (6-10 and 45-49). The
paper states three biological replicates of two pairs of cell groups (knockdown 231 vs 231,
knockdown 157 vs 157) and 30 fractions pooled into 5, i.e. 12 samples x 5 fractions = 60 runs. The
deposited `157-proteinGroups.txt` and `231-proteinGroups.txt` each carry experiments A-F with five
fraction columns, and the MAGE-D2 (Q9UNF1) LFQ intensities identify the knockdown arms directly:

- 157: A-C 772-774 (control), D-F 107-118 (knockdown)
- 231: A-C 142-171 (knockdown), D-F 700-773 (control)

(units 1e6; the letter sets therefore differ between the two cell lines, which is why the condition
could not be assumed.)

## Why it is still blocked

1. **Cell line to numeric series is not stated.** Nothing in the deposit or the paper says whether
   runs `A6`-`F10` are MDA-MB-231 and `A45`-`F49` MDA-MB-157 or the reverse; both proteinGroups files
   name the same experiments A-F, so the file names cannot bind them either.
2. **The IP-MS letters are unassigned.** Six runs `A`-`F` plus IP- and IgG-proteinGroups outputs
   imply 3 IP + 3 IgG, but no source says which letters are which.
3. **The XL-MS runs carry no group label.** `S1`-`S3` are described only by protocol prose.

## What would unblock it

A sample sheet, or the MaxQuant `summary.txt` (raw file to experiment), giving: numeric series to cell
line, and the IP versus IgG letters.

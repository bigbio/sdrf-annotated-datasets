# IPX0006040000 (PXD040645) — BLOCKED

- iProX: IPX0006040000 — https://www.iprox.cn/page/project.html?id=IPX0006040000
- ProteomeXchange: PXD040645 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD040645
- Publication: PMID 38128647 / doi:10.1016/j.mcpro.2023.100703 (PMC10835320)

## Status

**BLOCKED — no SDRF generated.** The run names cannot be mapped to the samples the paper describes.

## Dataset

MAGE-D2 in triple-negative breast cancer. Three subprojects: label-free proteomics after MAGE-D2
knockdown (60 runs), IP-MS (6 runs), crosslink MS (3 runs); Orbitrap Fusion Lumos/Fusion,
MaxQuant 1.6.3.3, pLink2.0.

## Why it is blocked

1. **Label-free runs.** The paper states three biological replicates of two pairs of cell groups
   (knockdown 231 vs 231, knockdown 157 vs 157) = 12 samples, and 30 fractions pooled into 5, which
   matches the 60 deposited runs. The names, however, use six letters (A-F) and two five-run numeric
   series (6-10, 45-49), and nothing states which letter is knockdown vs control, which series is
   MDA-MB-231 vs MDA-MB-157, or which letter is replicate 1/2/3.
2. **IP-MS runs.** Six files A-F plus IP- and IgG-proteinGroups outputs imply 3 IP + 3 IgG, but no
   source says which letters are IP and which IgG.
3. **XL-MS runs.** S1-S3 are described only by protocol prose; the deposit gives no group label.
4. **The mapping files are unreachable.** The `proteinGroups.txt` headers (the only run-to-group
   evidence) sit on the iProX download hosts, which fail from here, and the www.iprox.cn file API
   redirects to a CAS login; the PMC supplementary (mmc1-mm8) also cannot be fetched.

## What would unblock it

The `proteinGroups.txt` headers, or a sample sheet giving letter -> cell line, letter ->
knockdown/control, letter -> replicate, numeric series -> cell line, the IP vs IgG letters, and
confirmation that S1-S3 are the three XL-MS replicates.

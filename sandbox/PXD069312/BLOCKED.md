# PXD069312: BLOCKED

Reason: no-channel-map. No source states which TMT reporter channel holds which sample. The deposited MaxQuant search also carries a tenth channel (131N) with full signal that no source describes.

Unblock: the submitter supplies the table of TMT reporter channel to sample (all ten channels of the deposited search, including 131N) and says which reagent kit was used.

## What is established

- One TMT experiment (MaxQuant experiment SAM2), 20 raw files as 20 fractions (SD-1 to SD-18, SD-19-Repeat, SD-20-Repeat), Q Exactive HF, reporter-ion MS2.
- Trypanosoma brucei bloodstream form; three groups in triplicate: wild type, TbFUT1 cKO +Tet, TbFUT1 cKO -Tet (48 h).

## Sources checked

- PRIDE record and file list (22 files); mqpar.xml.
- combined.zip: txt/parameters.txt, txt/summary.txt, txt/proteinGroups.txt. Reporter columns are numbered 1-10 with no sample names.
- bioRxiv preprint 10.1101/2023.09.01.555878 (full text XML, Figure 4, supplementary PDF). Figure 4 legend says "indicated tandem-mass tags", but the figure as retrieved shows none. The S1 and S2 files are listed in the supplement but were not among the files retrieved.
- Europe PMC (supplementaryFiles for PPR718549 returned no archive); Crossref search (no journal version found).
- Authors' web apps linked from the paper (sam-d-p, sam-p-m, sam-d-m, sam-all .pages.dev): per-protein columns WT1-3, Plus1-3, Minus1-3, with no channel tags.

## Why a map was not inferred

- In proteinGroups.txt the TbFUT1 (Tb927.9.3600) corrected reporter intensities rise about 4-5 fold in channels 4-6 and are lowest in channels 7-9. This suggests 1-3 = wild type, 4-6 = +Tet, 7-9 = -Tet. It is an inference from the data, not a statement of the map, and it does not give the replicate order.
- The web-app values do not reproduce the deposited reporter intensities (per-protein pattern correlations of at most about 0.16), so they cannot be used to assign channels or replicates deterministically. The deposited search and the published table may differ.
- Channel 10 has a total intensity comparable to the others (about 6.2e9 against 5.1-5.7e9). The paper describes nine samples.
- The paper's methods say "TMT-6 plex", which cannot hold nine samples; mqpar.xml lists TMT10plex labels.

# PXD023574 blocked

Reason: the sources contradict each other on the TMT channel to cell line layout of the HeLa/K562 mixes, and neither version fits all runs.

Unblock: the submitter (C. Ctortecka / K. Mechtler lab) states the cell line per channel for the M1, M2 and M3 runs.

## Stated layouts (K = K562, H = HeLa; channels 126, 127N ... 131)

| source | Mix 1 | Mix 2 | Mix 3 |
|---|---|---|---|
| Methods text, PRIDE record, preprint | KKKKKHHHHH | HHHHHKKKKK | KHKHKHKHKH |
| Figure 2A | HKHKHKHKHK | KKKKKHHHHH | HHHHHKKKKK |

Cross-check only (median reporter intensities of marker proteins in supplementary tables mmc1/mmc5, not used to assign):
M1 runs look like KKKKKHHHHH, M2 like HHHHHKKKKK, M3 like HKHKHKHKHK. The M3 pattern matches neither source's "Mix 3".

## Further open points

- 12 `QExHFX4 ... uPAC ... DIA ... TKO_01-03` runs: instrument not named in the paper or record (from file name only Q Exactive HF-X).
- Paper says both "one technical replicate" (4 TKO runs) and "technical triplicates" for TKO.
- TKO11 strain per channel: Figure 2A colours only (126-127C his4 by a differently shaded green, 128N-129N met6, 129C-130C ura2, 131N-131C WT).

No SDRF draft was built, so there is no provenance record: a draft would have had to pick one contradicted layout.

Sources checked: PRIDE record and file list, paper, Figure 2, supplementary tables, preprint, GitHub ctorteckac/DIA-TMT, Thermo A40938 product page.

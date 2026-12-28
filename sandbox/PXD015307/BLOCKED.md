# PXD015307 - BLOCKED

Reason: no-channel-map. No readable public source assigns iodoTMT6 channels 126-131 to samples; the deposited study definitions inspected (Fig-1D, Fig-1E, Fig-4F) carry only default names such as "Fig-1D - [126]".

Unblock: the submitters (or someone with access to the article and its supplements) provide, per iodoTMT6 run, the sample in each channel, and the labelling design of the Fig-3A and Fig-5D gel runs.

## Public sources checked
- PRIDE project record and file list (PXD015307): 66 files; no design file or sample sheet.
- Europe PMC record for PMID 32132231 (PMC7196587): abstract only. Full text and supplementary files are not open access there; PMC efetch gives front matter only; the publisher page returned HTTP 403. No further attempts were made.
- Europe PMC author search for a related preprint: none found.
- Deposited .pdResult study definitions of Fig-1D, Fig-1E, Fig-4F; search settings of the Fig-1D, Fig-1E and Fig4-L results.
- First 64 KB of every raw file (sample descriptions and instrument).

## Notes for a later annotation
- Instruments from raw headers: Orbitrap Elite (Fig-1D, Fig-1E, Fig4-L), Orbitrap Fusion Lumos (the others). PRIDE lists Lumos and LTQ Orbitrap Velos.
- PRIDE lists human, mouse and rat; raw descriptions label Fig-1E mouse, Fig-2A human, Fig-4B and Fig-7B rat, Fig-4F and Fig-7l mouse.
- Fig-3A: 16 gel-area runs, described in the headers as "hepatocytes area 1-8" and "endoC-BH3 area 1-8".
- Fig-5D: 6 gel areas, "GSSG treated".
- Fig4-L: four label-free-looking insulin runs (headers "Gao insulin sample A-D"; file names control, heat_inactive_CTH, CTH_Cys, NaHS), searched with no enzyme, variable oxidation, N-ethylmaleimide and sulfide on Cys, 10 ppm and 0.6 Da. This subset could be annotated on its own; no SDRF was built here.

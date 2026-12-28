# PXD009956: BLOCKED

Reason: The deposit names the 20 DIA runs 170703_Tao_Global_DIA_{1,5,6,7,10}_{1..4}. No source read links the codes 1, 5, 6, 7, 10 to the five stages (egg, L3, L4, adult female, adult male). Supplementary Table S2 gives 'Replicate 1-4' per stage but no file names. In the deposited Spectronaut file the condition labels examined are the file-name codes (label '1' for the DIA_1 runs), not stage names. No map was found for the DDA library runs (gel lanes, bRP fractions, Prep2) either.

Unblock: Submitter to state which developmental stage each DIA code (1, 5, 6, 7, 10) stands for, to confirm that the _1 to _4 suffixes are the four biological replicates, and to state the sample (stage or pool) behind each DDA run.

## Checked
- PRIDE record and file list (84 raw files: 20 DIA, 64 DDA; 5 other files). PRIDE links no publication.
- Publication: Wang T et al. 2019, Int J Parasitol 49:311-320 (PMID 30771357, doi 10.1016/j.ijpara.2018.12.003). Only the abstract was read; the article is not in Europe PMC and the full text was not obtained.
- Supplementary Tables S1-S6: headers and first rows of each inspected. They contain no file names or run codes in what was inspected.
- SpectronautAnalysis.sne: read in ranges and searched for run names, condition records and stage words. Some ranges failed to download, so this search is not exhaustive. No stage name was found as a condition label.
- Raw headers of the DIA runs: instrument method and plate position only. 170703_Tao_Global_DIA_1_1.raw and _1_4.raw record the acquisition names DIA_2_3 and DIA_2_4, which the submitter should also explain.
- The two pdResult files (3 GB and 64 GB) and the prot.xml files were not opened.

The order of the codes was not used to guess stages.

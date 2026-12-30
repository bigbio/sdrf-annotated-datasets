# PXD039758 - blocked

Reason: no-channel-map. The MaxQuant output of all three reporter sets (TQ01, TQ02, TQ03) carries signal of similar total size in all six channels. The paper (PMID 36838681) assigns only 126 (Shannan Tibetan pigs), 128 (Linzhi Tibetan pigs) and 130 (Jiuzhaigou Tibetan pigs). No source read says what is in 127, 129 or 131, and none declares them unused.

Unblock: The submitter states, for each of WD290TQ01, TQ02 and TQ03, the sample in channels 127, 129 and 131 (group, pig or pool), and whether each 126/128/130 sample is one pig or a pool and which pigs it holds.

## Established
- 27 raw files: 3 sets (TQ01-TQ03) x 9 high-pH fractions; the deposited summary.txt of each set lists Fr1-Fr9 as fractions 1-9.
- Organism Sus scrofa, organ liver, label TMT6plex (paper), trypsin (summary.txt: Trypsin/P, 2 missed cleavages).
- Paper channel assignment: SNT=126, LZT=128, JZT=130. The values in supplementary Table S1 (SNT_n, LZT_n, JZT_n) agree best with reporter channels 1, 3, 5 of set TQ0n. This is a numerical comparison made for this note, not a statement by the authors.
- Raw header of WD290TQ01_Fr1.raw: Q Exactive HF-X. The PRIDE record lists Q Exactive HF; the paper says Q Exactive plus.
- summary.txt: variable Oxidation (M), Acetyl (Protein N-term), Deamidation (NQ); fixed Carbamidomethyl (C). The paper words deamidation as N-terminal.
- parameters.txt (TQ01-TQ03): MaxQuant 1.6.15.0, MS/MS tolerance (FTMS) 20 ppm.

## Open points
- The PRIDE description says Tibetan and Yorkshire pigs from Shannan, Linzhi and Jiuzhaigou were studied; the paper's proteomics reports Tibetan pigs only. That the other channels hold Yorkshire pigs is a possibility that no source states, so it is not used.
- The paper selects six pigs per region (18 Tibetan pigs) but Table S1 has three values per region. The paper text read does not describe pooling.
- No partial SDRF was written: omitting 127/129/131 would present them as unused.

## Sources tried
PRIDE record and file list; paper full text (PMC9960092); its supplementary Tables S1-S6 (headers and first rows; Table S1 values) and Figures S1-S2; members of TQ01-TQ03.zip (parameters.txt, summary.txt, proteinGroups.txt; the member listing of TQ01.zip shows no design or sample sheet); first 256 KB of one raw file; Europe PMC keyword searches for related studies; a keyword pass over the group's liver lipidomics paper (PMC10095695), which showed no TMT channel assignment.

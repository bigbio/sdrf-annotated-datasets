# PXD005521: blocked

Reason: the TMT channel-to-sample map cannot be established. The reporter-ion layouts in the deposited peak lists do not agree with the labelling scheme in the publication for the donor study (no run carries the described donor channels), and for the cell-type study the replicate (which decides whether 127 or 128 is the dermal-fibroblast ECM) is not recorded. The three unlabelled runs are not assigned to donors.

Unblock: the submitter supplies, for each of the 11 raw files, the experiment and replicate, and for each TMT run the reagent channel given to each donor or cell type (and what the seventh channel of the 214 runs holds); and the donor or ECM source of BM001, BM002_2 and BM003_2.

## Established

- Study: matrisome of cell-derived ECM from bone-marrow MSC (six donors), adipose MSC and neonatal dermal fibroblasts; Homo sapiens; Q Exactive; urea, PNGase F, Lys-C and trypsin.
- Deposit: 11 raw files. Three are essentially unlabelled (150219_122_HR_BM001, BM002_2, BM003_2); eight carry TMT reporters (four layouts, each with a second run of the same layout).
- Publication, section 2.4, donor study: replicate 1 donor 1 to 6 = 129N, 127N, 126, 130C, 128C, 128N; replicate 2 donor 1 to 6 = 126, 127, 128, 129, 130, 131.
- Publication, section 2.4, cell-type study: replicate 1 Bm 126, Der 127, Ad 128; replicate 2 Bm 126, Der 128, Ad 127.
- The supplementary tables give protein lists per donor or cell type. Neither they nor the supplementary figures name raw files.

## Reporter ions in the deposited MGF files

Mean share of the summed reporter intensity per spectrum, over spectra with at least two reporter peaks within 0.0025 m/z of the nominal TMT10 masses. Shares near 0.01 or below are read as isotope carry-over or noise; this reading is an inference.

| run | 126 | 127N | 127C | 128N | 128C | 129N | 129C | 130N | 130C | 131 |
|---|---|---|---|---|---|---|---|---|---|---|
| 150611_147_HR_TMT_15 | 0.171 | 0.244 | 0.009 | 0.02 | 0.116 | 0.189 | 0.009 | 0.006 | 0.236 | 0.0 |
| 160115_214_HR_7plex_TMT_2 | 0.15 | 0.122 | 0.006 | 0.131 | 0.134 | 0.188 | 0.004 | 0.005 | 0.135 | 0.125 |
| 160209_214_HR_7plex_TMT_techrep2 | 0.156 | 0.12 | 0.011 | 0.131 | 0.139 | 0.162 | 0.008 | 0.008 | 0.142 | 0.123 |
| 160217_147_HR_TMT_techrep | 0.171 | 0.247 | 0.008 | 0.017 | 0.115 | 0.185 | 0.009 | 0.005 | 0.242 | 0.0 |
| 160217_225_HR_6plex_TMT | 0.019 | 0.172 | 0.007 | 0.162 | 0.004 | 0.152 | 0.003 | 0.161 | 0.146 | 0.174 |
| 160217_225_HR_6plex_TMT_techrep | 0.01 | 0.175 | 0.004 | 0.165 | 0.002 | 0.153 | 0.003 | 0.164 | 0.148 | 0.176 |
| 160218_224_HR_3plex_TMT | 0.331 | 0.001 | 0.31 | 0.0 | 0.345 | 0.001 | 0.012 | 0.0 | 0.0 | 0.0 |
| 160218_224_HR_3plex_TMT_techrep | 0.336 | 0.001 | 0.313 | 0.0 | 0.34 | 0.0 | 0.009 | 0.0 | 0.0 | 0.0 |

- 147 runs: five filled channels (126, 127N, 128C, 129N, 130C). Replicate 1 needs six, including 128N, which holds about 0.02 (compatible with carry-over from 127N). Replicate 2 needs 131, which is empty.
- 214 runs ("7plex" in the file name): seven filled channels (126, 127N, 128N, 128C, 129N, 130C, 131). The publication describes no seven-channel mixture.
- 225 runs ("6plex"): 127N, 128N, 129N, 130N, 130C, 131. This matches neither donor replicate.
- 224 runs ("3plex"): 126, 127C, 128C. Compatible with the cell-type study, but only Bm (126) is the same in both replicates. Protein abundances could suggest which channel is which cell type; that would be a guess from the result, not a stated map.

## Other findings for a later annotation

- mzTab of the deposited Mascot results: precursor tolerance 10 ppm, fragment tolerance 0.015 Da (the PRIDE record and publication say 0.8 Da).
- Searched variable modifications include carbamylation and phosphorylation (S, T, Y) besides those the publication lists. TMT runs list TMT10plex, not TMT 6-plex.
- Raw-header method names: HCD28 (unlabelled), HCD32 (147 runs), HCD34 (214, 225, 224 runs). The publication gives NCE 28 and 32.
- The raw header of 150611_147_HR_TMT_15.raw records the original name 150611_149_HR_TMT_15.raw.

No SDRF was written: no TMT run has a complete channel map and the unlabelled runs have no sample assignment.

## Public evidence

- https://www.ebi.ac.uk/pride/archive/projects/PXD005521
- Ragelle H et al., Biomaterials 2017, PMID 28327460, PMC8191742, https://doi.org/10.1016/j.biomaterials.2017.03.008
- https://ars.els-cdn.com/content/image/1-s2.0-S0142961217301448-mmc1.docx and -mmc2.xlsx
- Files under https://ftp.pride.ebi.ac.uk/pride/data/archive/2017/03/PXD005521/

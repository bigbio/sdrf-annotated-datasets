# MSV000083199: Cavia porcellus spectral library

Reason: Run-to-biological-sample identity cannot be verified for 162 of the 217 acquisitions. The deposited 'File structure.xlsx' and the paper's Table S1 give tissue, instrument, LC gradient, preprocessing, digestion and search grouping for every run, but no animal, specimen or replicate column. The paper says tissue libraries reflect biological replicates and repeat injections without saying which run is which. Only 55 runs carry a sample code in the file name (32 distinct codes; myometrium and left-ventricle series). The other 162 do not: 46 PP_GP tissue-series runs, 39 SDS-PAGE runs numbered 308-910, 29 acetyl-lysine IP runs (OR7/OR9), 20 SDS-PAGE runs 13-189-1xx/2xx, 12 runs 150114_*, 12 Newcastle_* runs and 4 other muscle/heart runs. Separate source names would assert that these runs are independent biological units, and merging them by tissue or series would assert that they share one specimen; neither is supported (SDRF 2.0.0 section 9.2). No SDRF was built. The dataset is a candidate for sandbox/ pending depositor confirmation.

Unblock: 
- For each run: animal or specimen ID, fetal or adult stage, sex, and pregnancy/labour state
- For the PP_GP, PP_GPlibrary, Newcastle_1-4 and 150114_1-4 series: which runs are re-injections of one digest and which are different animals
- Which specimen was loaded in each SDS-PAGE lane (13-189 lanes 1-2; lanes 3, 4, 5, 7, 8, 9 of the 308-910 series)
- For OR7: the meaning of CTR/TSA, 1-3, A/B and the final _1/_2/_3; for OR9: whether _1 to _6 are fractions, injections or specimens
- Definitions of NP, TNIL, TIL and PTL, and whether animal 316 is TNIL (20151030 run) or TIL (160909 run)

## Checked

- `https://massive.ucsd.edu/ProteoSAFe/QueryMSV?id=MSV000083199` — deposit record (MassIVE PROXI JSON, prefetched)
- `https://datasetcache.gnps2.org/datasette/database/filename.json?dataset=MSV000083199` — file listing, 1002 entries; 109 .raw and 108 .wiff match Table S1 one to one
- `https://doi.org/10.1002/pmic.201900156` — paper main text, supplementary File S1 (extended methods), Table S1, supplementary figure legends
- `ftp://massive-ftp.ucsd.edu/v02/MSV000083199/updates/2018-12-10_Rep_sci_daca7f1b/other/File structure.xlsx` — run-to-protocol and run-to-search-group table
- `ftp://massive-ftp.ucsd.edu/v02/MSV000083199/updates/2018-12-10_Rep_sci_daca7f1b/other/description.docx` — deposit description
- `ftp://massive-ftp.ucsd.edu/v02/MSV000083199/updates/2019-01-07_Rep_sci_23be34a0/other/` — individual_tissue_specific.R, myo_library.R, heart library.R: library merge order only
- `ftp://massive-ftp.ucsd.edu/v02/MSV000083199/ccms_parameters/params.xml` — submission parameters, plus those of the 2018-12-10 update
- `ftp://massive-ftp.ucsd.edu/v02/MSV000083199/raw/spectra/` — header slices of 9 .raw and 3 .wiff runs: no animal or replicate field seen
- `https://doi.org/10.1101/514760` — bioRxiv preprint: record and abstract only
- `https://www.physoc.org/?p=64105` — related conference abstract (fetal vs adult guinea pig heart): page refused automated access (HTTP 403); only a search-engine summary was seen

## Notes for a later annotation

- Instrument headers disagree with Table S1 and File structure.xlsx on 3 probed series: Newcastle_1_1 is Q Exactive Plus (table: QExactive); OR9 _1 is Orbitrap Elite (table: LTQ-OrbiTrap); OR7 CTR1A_1 is Q Exactive (table: LTQ-OrbiTrap). Unprobed runs of these series were not checked.
- Animal code 316 is labelled TNIL in 20151030_316TNIL_DDA_16.raw and TIL in 160909_11_TIL_316_DDA.wiff.

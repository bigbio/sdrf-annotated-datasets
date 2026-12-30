# Known issues

Datasets where the deposit itself, or PRIDE's record of it, has a problem that annotation
alone cannot fix. The SDRFs stay in the repository: they sync to PRIDE, and each entry
states what is wrong and how it was checked, so pipelines can skip or adjust and
curators can follow up with the submitters.

## Severity

| Severity | Meaning | What a pipeline should do |
|---|---|---|
| **Critical** | The deposit cannot be reprocessed as annotated: the referenced data file holds no spectra, or no MS2 spectra. | Skip the dataset, or only the listed runs where the entry names single runs. |
| **Major** | Reprocessing runs but gives wrong or misleading results unless corrected. For example, the wrong labelling design or the wrong organism. | Do not use until resolved. |
| **Moderate** | Repository metadata contradicts the deposited files. The SDRF follows the files. | Use the SDRF, and treat PRIDE's field as unreliable. |
| **Minor** | Metadata is incomplete but not wrong. For example, a sample property that is not recoverable. | Use as is. |

## Critical: data file is not instrument data

Category: `data-file-not-spectra`. Each SDRF references a `.raw` file that exists in the
PRIDE deposit but contains no spectra. A Thermo `.raw` file is typically tens of
megabytes to gigabytes.

| Dataset | `comment[data file]` | Size | What the file actually is | Other files in the deposit |
|---|---|---|---|---|
| PXD024341 | `P8_2_.raw` | 2,239 B | PRIDE submission metadata (MTD) text | `PEPTIDES.TXT`, `PROTEIN_GROUP.TXT` |
| PXD024362 | `P6_2_.raw` | 2,234 B | PRIDE submission metadata (MTD) text | `PEPTIDES.TXT`, `PROTEIN_GROUP.TXT` |
| PXD024365 | `P8_1_.raw` | 2,236 B | PRIDE submission metadata (MTD) text | `PEPTIDES.TXT`, `PROTEIN_GROUP.TXT` |
| PXD038474 | `DWJ_20210318_Rpb3.raw` | 3,707 B | PRIDE submission metadata (MTD) text | `DWJ_20210318_Rpb3_GG_M.xlsx` |
| PXD043396 | `peptides2.raw` | 14,333 B | Excel workbook (`.xlsx`) renamed to `.raw` | `proteins.xlsx` |
| PXD021469 | `F9265LQ_Con_02_Slot2-42_1_1104.d.zip` | 9,206 B | PRIDE submission metadata (MTD) text | 11 other `.d.zip` runs, `txt.zip` |

How this was checked: file sizes come from the PRIDE Archive file listing
(`/pride/ws/archive/v3/projects/<PXD>/files/all`). The first bytes of each file were read
over HTTP from the PRIDE FTP mirror. None of these deposits contains another raw or
peak-list file that the SDRF could point to instead.
PXD021469 is different: only this one of its 12 runs is affected, and a pipeline should skip only
this run. The complete file was read. The zip directories of the other 11 archives were read, and
they list `analysis.tdf` and `analysis.tdf_bin`. The deposited MaxQuant search used all 12 runs.

Resolution: the submitters re-deposit the instrument files.

## Critical: some raw files of the deposit are damaged

Category: `damaged-raw-file`. Some of the referenced `.raw` files have a normal size but
no Thermo file signature, so they cannot be opened. One file (PXD021022) has a valid
signature, but it is truncated. The SDRF keeps their rows. The other runs of the same SDRF
have a valid signature. A pipeline should skip only the runs listed here, not the dataset,
and should not treat the design as complete. The same applies to a Bruker `.d.7z` archive
that is not complete and cannot be unpacked in the normal way.

| Dataset | Damaged runs | Intact runs in the SDRF | What is lost | Evidence |
|---|---|---|---|---|
| PXD054693 | 12: `Capan2_12H_010124_R1.raw` to `_R3.raw`, `H6c7_12H_010124_R1.raw` to `_R3.raw`, `PANC1_12H_311223_R1.raw` to `_R3.raw`, `hTERT_12H_010124_R1.raw` to `_R3.raw` | 36 (0, 6 and 18 h) | The whole 12 h time point of all four cell lines | The first 4 kB hold only `0xFF` bytes; at eight positions across each file 94 to 100 % of the bytes are `0xFF`. The submitters' MaxQuant output (`12H_txt.zip`) reports 0 MS and 0 MS/MS spectra for `hTERT_12H_010124_R1` |
| PXD070325 (`PXD070325-phospho.sdrf.tsv`) | 2: `MIAPaCa2_Phosphoproteomics_siRNA1_1.raw`, `MIAPaCa2_Phosphoproteomics_siRNA2_3.raw` | 7 | One of three replicates in each of the two siRNA groups | No Thermo signature at the start of the file. Size and checksum equal the submitters' own checksum list, so the files were damaged before the upload |
| PXD057999 | 1: `ErSO230531_ClapIL6_8_J15_CALPRO_A50802_RD8_1_10863.d.7z` (`PXD057999-Sample-30`) | 36 | One of eight runs of the day 15 calprotectin group | The 7z start header gives an end header with offset 0 and size 0, so the archive has no file list. The size is 7,255,060,674 bytes, against 14,931,261,384 bytes for run 9 of the same group. The submitters' DIA-NN log (`report.log.txt`) shows that the search used this run, so the original data were readable |
| PXD021022 | 1: `P16186-10.raw` | 19 | SCX fraction 10 of 20 for all eight iTRAQ samples | The file ends after 1,014,892 bytes; the other 19 files have 448 to 608 MB. It starts with a valid Thermo signature, but only the first part of the run is there. The deposited search file (`.msf`) records 465,513 kB for the same file, so the search used the complete file |
| PXD020164 | 2: `BRAVE_FF_Saliva_211_P_16Nov19_Merry_19-09-02.raw`, `BRAVE_FF_Saliva_213_P_16Nov19_Merry_19-09-02.raw` | 20 | The post-exercise run of donors 11 and 13, so two of 11 pre/post pairs | Both files start with a valid Thermo signature, but the end is missing. They have 223,724,557 and 110,903,296 bytes, against 600 to 653 MB for the other 20 files. The run header address in the file is after the end of the file (573,636,928 and 596,491,664). The deposited `msms.txt` has matches over the full gradient of both runs, so the search used complete files |
| PXD036068 | 1: `QE_02858_20210219_RQ026_2021_HUVEC_COVID120hN2_precolumn_002.raw` | 22 | The second injection of one sample (SARS-CoV-2 exposure, 120 h, replicate N2). The first injection of the same vial is intact | The file starts with a valid Thermo signature and has a complete instrument method. The data end at byte 317,456,383. After that, all blocks that were read hold only zero bytes. The file has 21,891,249,376 bytes, against 1.1 to 1.5 GB for the other 22 files. The deposited MaxQuant table (`MQ_proteinGroups_120h.txt`) has 8,966 MS/MS counts for this run, near the 9,034 of the first injection, so the search used an intact file |
| PXD011672 | 1: `P3643_WTTGFb_1_1_1_1_01_10628.d.zip` (`PXD011672-Sample-5`) | 23 | Nothing, if the archive is unpacked from its local headers. Usual zip programs refuse it, and then one of four replicates of the wild-type, TGF-beta 1 group is lost | The file ends after the last member, and the zip central directory is missing. The size of `analysis.baf` in its data descriptor agrees with `BafSize` in `analysis.sqlite` (6,005,924,461 bytes, modulo 2^32); the CRC of this member was not checked. The deposited MaxQuant search used the run |
| PXD012794 | 1: `P3536_CIS24hrG_1_2_1_1_01_9811.d.zip` (`PXD012794-Sample-26`) | 29 | Nothing, if the archive is unpacked from its local headers. Usual zip programs refuse it, and then one of three replicates of the CIS-/-, G-CSF, 24 h group is lost | The file ends after the last member, and the zip central directory is missing. All members that were unpacked have a correct CRC. The size of `analysis.baf` in its data descriptor agrees with `BAFSize` in `analysis.sqlite` (5,922,294,315 bytes, modulo 2^32); the CRC of this member was not checked. The deposited MaxQuant search used the run |
| PXD041595 | 1: `esf4_0486_siHUWE1-969_Slot1-10_1_672.d.zip` (`PXD041595-Sample-10`) | 20 | One of three runs with the HUWE1 siRNA 969 | The archive is cut off. It has the size of 2,893,708,928 bytes that PRIDE lists, but no zip central directory. `analysis.tdf` is complete. The method folder and the end of `analysis.tdf_bin` are missing. The deposited DIA-NN table has 88,299 precursors for this run, so the search used an intact file |
| PXD065294 (`PXD065294-SILAC.sdrf.tsv`) | 1: `Dejauwne_JSRe0254_19_D-9hr_LysC_Prot_rep2_5-8-2025_16-00-14_6108.mzML` (`PXD065294-SILAC-Sample-3`) | 34 | The first 586 spectra (index 0 to 585) of one of three runs of this sample. The later spectra are present, but a normal mzML reader stops at the start | Bytes 0 to 5,349 hold an mzML header with an empty spectrum list and closing tags. After that, all parts that were read hold only zero bytes, up to byte 59,492,699, where the data start with spectrum index 586. The file has 5,360,891,752 bytes and a complete index at the end |
| PXD009910 | 43: all `180201_MD_HDAC_HDDDDA_*.raw.zip` except `..._0min_C.raw.zip` and `..._QC_1b.raw.zip`. `..._QC_1b` opens, but the run is empty (lock mass data only) | 1 (`180201_MD_HDAC_HDDDDA_0min_C.raw.zip`, `PXD009910-Sample-11`) | The peak data of the full time series and of the QC runs. The three deposited Mascot peak lists (`F007775.mgf` to `F007777.mgf`) still have selected MS/MS spectra of most runs | 34 archives are cut off: they have the size that PRIDE lists, but no zip central directory. In 9 archives (`0min_B`, `15min_C`, `15min_D`, `30min_A`, `30min_D`, `1h_D`, `2h_C`, `4h_D`, `QC_8`) the central directory is present, but some peak data members do not start at their listed position; 5 of them have 4.6 to 5.8 MB of surplus bytes |

How this was checked: the first 4 kB and eight 16 kB blocks spread over each `.raw` file
were read over HTTP from the PRIDE FTP mirror, for all 48 runs of PXD054693 and all 9 runs
of `PXD070325-phospho.sdrf.tsv`. The files were not read in full. Neither deposit contains
a peak-list file of the damaged runs. For PXD057999, the 7z start headers were read over
HTTP from the PRIDE FTP mirror, and the acquisition metadata were read from the other 36
archives. The archives were not read in full.
For PXD021022, the sizes of all 20 `.raw` files on the PRIDE FTP mirror were compared, and
the truncated file was read in full.
For PXD020164, the first 60 kB of all 22 `.raw` files were read over HTTP, and the run header
address was compared with the file size. The files were not read in full.
For PXD036068, 17 blocks of 2 MB between byte 600,000,000 and the end of the damaged file were
read over HTTP, and the end of the data was found with a binary search. For each of the other 22
files, blocks at 30, 60 and 99 % of the file hold normal data. The files were not read in full.
For PXD012794, the first 40 MB and the last 24 MB of the damaged archive were read over HTTP, and
the members were unpacked from their local headers. The zip directories of the other 29 archives
were read and are complete. This run can still be recovered, for example with a streaming unzip tool.
For PXD041595, the damaged archive was read over HTTP and unpacked from its local headers. The frames up
to 3083 s of the 3602 s run could be unpacked with such a method, but not with normal zip tools. The zip
directories of the other 20 archives were read and are complete. The other archives were not read in full.
For PXD065294, the first 3 MB and other parts of the damaged file were read over HTTP, and the start of
the data was found with a binary search. For all 35 files, blocks at 2, 25, 50, 75 and 95 % of the file hold
normal data, and the end of the file is complete. The files were not read in full.
For PXD009910, the last 70 kB of all 45 archives and the start of the members listed in the 11 zip
directories were read over HTTP. The peak data were not unpacked and no CRC was calculated.

Resolution: the submitters re-deposit the damaged files. Until then these runs cannot be
reprocessed.

## Critical: data archive lacks the peak data

Category: `damaged-raw-file`. Some referenced Bruker `.d.zip` files open, but do not list a
peak data file (`analysis.tdf_bin`). In its place is `analysis.tdf_bin_Error.txt` ("This
file cannot be downloaded"). The SDRF keeps the rows, which still describe the deposited
result tables. A pipeline should skip the runs listed here. The two intact runs of
PXD063384 are both vehicle (DMSO) controls, so no treatment contrast of the design can be reprocessed from raw
data.
In PXD010379 the format is an older one: the peak data file is `analysis.baf` in a `.d.7z` archive.

| Dataset | Damaged runs | Intact runs in the SDRF | What is lost | Evidence |
|---|---|---|---|---|
| PXD063384 | 18: `AD_MS_052_DMSO_C_S3-H3_1_7943.d.zip`, `AD_MS_052_DMSO_D_S3-H8_1_7950.d.zip`, `AD_MS_052_NP_A_S3-B9_1_7935.d.zip`, `AD_MS_052_NP_B_S3-H2_1_7942.d.zip`, `AD_MS_052_NP_C_S3-H7_1_7948.d.zip`, `AD_MS_052_NP_D_S3-H12_1_7955.d.zip`, `AD_MS_052_OB-b3_A_S3-B6_1_7931.d.zip`, `AD_MS_052_OB-b3_B_S3-B11_1_7938.d.zip`, `AD_MS_052_OB-b3_C_S3-H4_1_7944.d.zip`, `AD_MS_052_OB-b3_D_S3-H9_1_7951.d.zip`, `AD_MS_052_OP1_A_S3-B8_1_7934.d.zip`, `AD_MS_052_OP1_B_S3-H1_1_7940.d.zip`, `AD_MS_052_OP1_C_S3-H6_1_7947.d.zip`, `AD_MS_052_OP1_D_S3-H11_1_7954.d.zip`, `AD_MS_052_PP2_A_S3-B7_1_7932.d.zip`, `AD_MS_052_PP2_B_S3-B12_1_7939.d.zip`, `AD_MS_052_PP2_C_S3-H5_1_7946.d.zip`, `AD_MS_052_PP2_D_S3-H10_1_7952.d.zip` | 2: `AD_MS_052_DMSO_A_S3-B5_1_7930.d.zip`, `AD_MS_052_DMSO_B_S3-B10_1_7936.d.zip` | All four treatments (NP, OB-b3, OP-1, PP-2) and DMSO replicates C and D | No listed `analysis.tdf_bin`. Some of these zips hold truncated, unlisted bytes of it, which normal unzipping does not extract; no complete copy was found. `OP1_D` also lists no `analysis.tdf` |
| PXD010379 | 1: `20170531_PX_E01_Ana_iRAS_02b_2-D4_01_10271.d.7z` (`PXD010379-Sample-4`, second injection) | 11 | The raw spectra of one of two injections of one iRAS sample. The first injection is intact | The archive unpacks without an error, but has no `analysis.baf`. It has 55,854,112 bytes, against 448 to 587 MB for the other 11 archives. The peak list `ProteinAnalysisResults.mgf` in the same archive has 32,327 MS/MS spectra. The deposited MaxQuant `summary.txt` lists 2,146 MS and 32,333 MS/MS spectra for this run, so the search used the complete run |

How this was checked: the zip listings of all 20 runs were read by byte range from the
PRIDE FTP mirror. The archives were not downloaded in full, and the contents of the two
listed `analysis.tdf_bin` files were not checksummed.
For PXD010379, the damaged `.d.7z` archive was downloaded and unpacked in full. The member lists of the other 11
archives were read over HTTP, and all list an `analysis.baf` of 0.9 to 1.3 GB. This run can still be searched
with its peak list.

Resolution: the submitters re-deposit the 19 archives. Until then these runs cannot be
reprocessed from raw data.

## Critical: `.wiff` file without its `.wiff.scan` file

Category: `damaged-raw-file`. A SCIEX run has two files: `.wiff` holds the method and the
index, and `.wiff.scan` holds the spectra. For the runs listed here only the `.wiff` file is
in the deposit. The SDRF keeps the rows, which still describe the deposited result table. A
pipeline should skip only these runs.

| Dataset | Runs without spectra | Intact runs of the project | What is lost | Evidence |
|---|---|---|---|---|
| PXD019357 | 7: `sajict_L140618_SW_T1.wiff` to `_T3.wiff`, `sajict_L140618_SW_Fp1.wiff` to `_Fp3.wiff` (`PXD019357-DIA.sdrf.tsv`), `sajict_L140618_IDA_mix.wiff` (`PXD019357-DDA.sdrf.tsv`) | 89 (`.zip` files) | The complete intratumor test: three total and three depleted extracts of one tumor, and their mix | The PRIDE file list has no `.wiff.scan` file. The seven `.wiff` files have 6.9 to 8.6 MB. The `.zip` files of the other runs hold a `.wiff` and a `.wiff.scan` file |
| PXD008464 | 24, all runs: `<tissue>_<n>_2ug_002_SWATH_3rd.wiff` (`PXD008464-DIA.sdrf.tsv`) and `<tissue>_<n>_8ug_002_DDA_3rd.wiff` (`PXD008464-DDA.sdrf.tsv`) | 0 | The spectra of the complete project: ear, tassel, embryo and root of maize, three replicates each. The deposited ProteinPilot `.group.xml` files and the Skyline reports `Peptides.csv` and `Transitions.csv` stay usable | The PRIDE file list and the FTP folder have no `.wiff.scan` file. The 12 SWATH `.wiff` files have 7.4 MB each, and the 12 library `.wiff` files have 16.9 to 18.0 MB |

How this was checked: the complete PRIDE file list was read. All 96 `.wiff` files were read
over HTTP from the PRIDE FTP mirror. The spectra files of the other runs were not read in full. For PXD008464, the
PRIDE file list and the FTP folder were read, and all 24 `.wiff` files were opened.

Resolution: the submitters deposit the missing `.wiff.scan` files.

## Critical: run without MS2 spectra

Category: `no-ms2-spectra`. The `.raw` file is intact and opens normally, but the run holds
only MS1 spectra. Nothing can be identified in it, and reporter ions cannot be quantified.
This is not a damaged file. The SDRF keeps the rows. A pipeline should skip only the runs
listed here; the other runs of the SDRF are not affected.

| Dataset | Runs without MS2 | Other runs in the SDRF | What is lost | Evidence |
|---|---|---|---|---|
| PXD086820 | 1: `wAL00329.raw` (16 rows) | 71 | 13 single cells, with the carrier, the reference and the negative control of this run | The deposited MaxQuant `summary.txt` gives 4802 MS and 0 MS/MS spectra. The deposited `wAL00329.mzML` holds 4802 spectra, all with MS level 1. The `.raw` file has a valid Thermo signature, but only 23 MB; the other runs have 261 MB or more |

How this was checked: `summary.txt` and `wAL00329.mzML` were read in full over HTTP from
the PRIDE FTP mirror; of the `.raw` file only the first 4 kB were read. No other run in
`summary.txt` has 0 MS/MS spectra.

Resolution: none expected; the run has to be left out of identification and quantification.

## Major: fraction run that mostly repeats the preceding fraction

Category: `suspected-carry-over`. The run is assigned its fraction by vial position, but it
has few identifications and most of them are shared with the run of the fraction before it.
The SDRF keeps the rows. A pipeline should not use the listed run as a measurement of that
fraction.

| Dataset | Run | SDRF says | What the search results show |
|---|---|---|---|
| PXD011653 (`PXD011653-fractionated.sdrf.tsv`) | `a09586.raw` (6 rows) | IT-MS3 method, fraction 4 | 468 peptides, against 4,800 to 5,300 in the runs of the neighbouring fractions; 340 of them are also in `a09585.raw` (fraction 3) |

How this was checked: peptides with rank 1 and `passThreshold="true"` were compared between
the deposited mzIdentML files of `a09584` to `a09587`. That this is carry-over after a
failed injection is an inference; no source says so.

Resolution: the submitters confirm what was injected.

## Major: labelled experiment annotated as a single label-free sample

Category: `collapsed-multiplex`. Each SDRF has one row labelled `label free sample`,
but the deposit is a multiplexed run: several labelled samples were pooled and measured
in the one raw file. Quantification with these SDRFs would treat the pool as one
sample. Each needs one row per label channel, with its channel-to-sample map. The same
problem arises when the row already carries a multiplex tag such as `TMT6PLEX` but still
collapses the whole pooled `.raw` to a single source, with no reporter-channel column
and no stated channel-to-sample assignment.

| Dataset | Labelling | Evidence |
|---|---|---|
| PXD027232 | TMT10plex, 6 samples | Raw header method `Fusion_TMT10_PTM_60min...`; deposited `LC-MS data.xlsx` quantifies Sirt7KD1-3 and Sirt7ctr1-3. Which channel carries which sample is not stated anywhere |
| PXD004372 | TMT6plex, 6 E. coli secretome samples | PRIDE `sampleProcessingProtocol` labels the seven ATCC strains (O111:H8, O145, O26:H11, O103:H11, O45:H2, O121:H19, K12 MG1655) with tandem-mass-tag reagents, pools them, and fractionates to 12 high-pH RP fractions run as technical replicates. The paper (Proteomics 2017, PMID 28070933) quantifies the six "big-six" strains against K12 but never states which reporter (126-131) carries which strain; the deposited `pep.xml`/`prot.xml` show only TMT6plex modifications with no per-channel sample names. The raw filenames say `7TMT` (7 strains in the `Ecoli_Seven_nr` search database) while the registered label is TMT6plex (6 reporters), so the seventh strain does not correspond to a distinct label channel; the channel-to-strain map is not stated anywhere |
| PXD044020 | TMTpro, plex not stated | Protocol sets TMTpro on K and peptide N-termini; the paper (Cell 2024, PMC11145561) pools three conditions (empty vector, MBC-TurboID, BCAT2-TurboID) in one run. No sample sheet or channel map is deposited or published |
| PXD045730 | TMT6plex, 3 pooled TMT runs × bRP fractions | PRIDE `sampleProcessingProtocol` pools TMT-labelled GroTAC1/GroTAC2 vs Myc-control samples (n = 3; 1/2/6 h, 42 °C) and fractionates each pool (6 or 8 fractions): 20 `.raw` total, `MI_fr1–8`, `MI478_fr1–6`, `MI490_fr1–6`. The paper (EMBO Rep 2025, PMC12373786/PMID 40562793) publishes no channel-to-sample table, and the deposited MaxQuant `txt.zip` labels reporter channels only generically (`Reporter intensity corrected N <run>`). Which TMT channel carries which construct/time point/replicate is stated nowhere — no sample sheet in PRIDE, none in the paper or the biostudies source data |
| PXD005236 | TMT10plex, 10 samples | Protocol labels 10 samples with TMT 10-plex, pools them and fractionates into 8 high-pH RP fractions, each analysed on Orbitrap Fusion, so every `.raw` is a pooled 10-plex slice. Paper Table 3 / GEO GSE92601 name the 10 samples (WT1/2(DA50289), ORF1(DA50290) 1/2 ±IPTG, SVI3-3(DA50288) 1/2 ±IPTG) but assign **no reporter channel to any sample**; the deposit (8 `.raw` + one `.msf`, no design sheet) states the exact reporter→sample map nowhere |
| PXD005894 | TMT6plex, 6 final pooled samples | Protocol pools biological replicates into 6 TMT sixplex-labelled samples but assigns **no reporter channel to any sample**; the SDRF keeps run-level sources (`Gustavo-Vega_TMT_TPV1A/B` … CID/HCD pairs) with no per-channel map. c-di-GMP/BCG pellicle strains WT, ΔPDE, ΔDGC are never tied to a channel |
| PXD055203 | TMTpro 16-plex, cervical cancer | Protocol labels 16-plex TMTpro and pools each TMT set for high-pH fractionation; the SDRF source names are acquired `_GroupNN.tar`/DIA archive names, not samples, and assign **no channel to any of the 139 patients**. Channel→patient map appears only in the paper's extended data, not in the deposit |
| PXD009495 | TMT10plex thermal proteome profiling, E. coli + HepG2 | Thermal proteome profiling (meltome, 2D-TPP, TPP-CCR, ΔtolC mutants). Each `.raw` is one SEC fraction of a pooled TMT10plex run (10 channels = 10 temperatures or drug concentrations), but the SDRF has one row per `.raw` with `comment[label]=TMT10plex` and no channel. The paper (PMC6056769, PMID 29980614) defines per-experiment channel schemes in Dataset EV1/3/4/5 (meltome temperatures), EV8 (TPP-CCR concentrations), EV9–12 (2D-TPP concentrations × temperatures), but the SDRF's generic `Sample_N` sources never record which experiment/replicate each run belongs to, and the ΔtolC `Ecoli_mutants_170405` run (52 files) has no published channel map in any EV. PRIDE holds only `.raw`/`.dat` plus the SDRF — no design sheet |
| IPX0002466000 | iTRAQ (phospho + proteome), OSCC | One row per pooled iTRAQ run: sources are pool names (`OSCC_7779TPSY01` …) each spanning up to 24 fraction files, with **no channel/reporter column** and no per-channel sample map anywhere |
| IPX0003183000 (renamed from PXD043263) | TMTpro per SDRF; paper states TMT 6-plex or 10-plex | One row per fraction `.raw` in the TMT families (`20161022-Group1-TMT-R1/R2F*`, `20170418_Group3_TMT_R1/R2E*`, `20200826_ANTICANCER-TMT10-TOP-F*`), `comment[label]` is the bare `TMTpro` with **no channel**, and no reporter channel is assigned to any sample. The accompanying paper (J Pharm Anal 2024, PMC10859532) quantifies the MCF7 78-drug panel with TMT (6-plex or 10-plex, channels 126–131) and never states which channel carries which sample |
| PXD000752 | iTRAQ 8-plex, 2 pools × 36 IPG fractions | PRIDE `sampleProcessingProtocol` labels samples with 8plex iTRAQ then separates by IEF; each `.raw` fraction is one slice of a pooled 8-plex, so it holds all 8 channels. The only source names are the pools (`alveolar macrophage iTRAQ plex 1/2`); which reporter carries which subject is not recorded |
| PXD000928 | iTRAQ 8-plex, 2 pools × IPG fractions | PRIDE `sampleProcessingProtocol` labels with 8plex iTRAQ and isoelectric focusing; each `.raw` is a pooled 8-plex slice. Source names collapse to `melanoma lymph-node metastasis iTRAQ plex I/II` with no per-channel sample map |
| PXD000996 | iTRAQ 8-plex, 2 pools × 72 IPG fractions | Same Karolinska HiRIEF iTRAQ 8-plex design; PRIDE `sampleProcessingProtocol` states 8plex iTRAQ + isoelectric focusing. Rows use only pool-level sources (`thyroid cyst fluid iTRAQ plex 1/2`), no channel map |
| PXD001808 | iTRAQ 8-plex, 3 pools (15 cases + 5 controls) | `sampleProcessingProtocol` describes three 8-plex experiments "each with one reference pool (113 reporter), two controls … and five cases", but the SDRF keeps only pool-level sources (`BALF exosome iTRAQ plex 1-3`); the exact channel→subject assignment is not recorded and not recoverable from file names |
| PXD003702 | iTRAQ 8-plex, 6 pools × IPG fractions | PRIDE `sampleProcessingProtocol`: "processed using FASP with trypsin, iTRAQ and HiRIEF". Each fraction `.raw` is a pooled 8-plex slice; sources are named only by pool (`ascending aorta tissue iTRAQ 2013apr23_pool1_pool1` …), no channel map |
| PXD006536 | iTRAQ 4-plex, 1 pooled sample (technical replicates) | Experiment 3 of Lin et al. (2017, Front. Plant Sci., PMID 28751896) labels the four technical replicates of the same pooled elongating internode II tissue (biological rep 2) with 4-plex iTRAQ and then splits each into 12 high-pH fractions (the 12 `Bart_Rice_iTRAQ_XX…_*.raw`). The 4 channels (ITRAQ114–117) of every fraction carry the **same** sample, so there is no per-channel sample map; the SDRF keeps one row per channel with `comment[label]` and `comment[technical replicate]` 1–4 as the only channel distinction |
| PXD037221 | TMT (9-plex), E. coli K-12 W3110 / ΔglyA / N-15 | iProX deposit (IPX0005140000): 10 `.raw` fractions `HFX4_FFRA20H101796–805-1A.raw` + Proteome Discoverer exports. PD PSM/PeptideGroups/Proteins tables quantify only generic `Abundance: 127N/127C/…/131` channels with an empty `Quan Info` column — no per-channel sample names anywhere. Paper (Shi et al. 2022, *Microbiol Spectr* 10:e02501-22, DOI 10.1128/spectrum.02501-22, PMC9769978) labels lysates of W3110, W3110 ΔglyA and N-15 but its single supplement (`s0001`, Tables S1–S3, Figs S1–S2) gives no channel→strain map (Fig S2 groups only W/A/N). Data Availability cites iProX PXD037221 and NCBI PRJNA882203/PRJNA885173 only — no Zenodo/figshare/OSF/Dryad/GitHub layout. Which TMT channel carries which strain/replicate is not stated in the paper, the supplement, the deposit or its result tables, and is not recoverable from file names |
| PXD042252 | iTRAQ 8-plex, model mixture + noDE/DE method benchmark | PRIDE `sampleProcessingProtocol` builds a three-proteome (yeast/human/E. coli) peptide mixture: yeast peptides are labelled across all 8-plex reporter channels (113–118) at a designed 10:6:1 spike-in ratio, human in 119 and E. coli in 121, to measure reporter-channel interference for turboDDA (DDA without dynamic exclusion, "noDE") vs DE. SDRF keeps one row per `.wiff` with `comment[label]=NT=iTRAQ` (no channel); the reporter channels are spike-in mixture components of a DDA-method benchmark, not distinguishable biological samples, and no per-channel per-injection sample map is stated |
| PXD018453 | TMT 11-plex, 5 cell types × 2 (PISA + expression) + linker | PISA-Express (Nat Commun 12:6558, 2021, PMID 34772928): each replicate (set `20200226_PISA_PSC_{1,2,3}`) is one 11-plex TMT run fractionated into 24 `.raw`; the deposit `sampleProcessingProtocol`/`dataProcessingProtocol` state "TMT11 labelling" with a pooled TMT11 normalization (linker) channel, and MaxQuant `proteinGroups.txt` carries 11 reporter channels ("Reporter intensity corrected 0–10"). Supplementary Data 1 (MOESM4) names the 11 per-replicate raw channels — RAW_Sm_{hFF,RKO,iPSC,EB,ESC} (PISA, pooled 48–59 °C), RAW_Exp_{…} (37 °C expression), Linker — but which specific reporter isotope carries which sample is not stated in the paper, supplementary or deposit. The SDRF keeps one row per `.raw` labelled only with the reagent plex, no per-channel map. Also note: the 10-plex vs 11-plex question — the paper describes "multiplexing ten tandem mass tags (TMT10)" (the 10 sample channels) while the deposit protocol and MaxQuant channel count show the 11-plex (TMT11) kit with the 11th channel as the pooled linker; the SDRF's label has been corrected to TMT 11-plex. |
| PXD050214 | TMT6plex (per SDRF) | CP-HCP sibling of PXD049970/PXD050183, same paper (J Proteome Res 2024, PMID 39382319, DOI 10.1021/acs.jproteome.4c00158). Deposit `sampleProcessingProtocol` describes three channels — a carrier/BOOST E. coli channel (µg E. coli, TMT), a sample channel (ng E. coli against µg BSA, separate TMT label) and an interference-detection channel of BSA peptides (µg, another TMT label) — but only two `.raw` files are deposited (`ea17066_20240225013125.raw`, `ea17067_20240225032300.raw`) and, unlike the PXD050183 sibling, their file names carry no channel label; there is no sample/design sheet, the deposited `PXD050214_community_annotated.sdrf.tsv` is identical to ours (two rows, `comment[label]=NT=TMT6plex`, no channel column), and the pepXML/mzML contain TMT-labelled searches with no per-channel reporter quantitation, so the channel→sample map is not recoverable. The SDRF keeps one row per `.raw` (`Ecoli_Carrier_1`, `Ecoli_Sample_1`) treated as single samples. |
| IPX0006535000 | TMTpro 16-plex reporters (127N–134N), 31 fractionated batches (b2–b32) × ~29–30 fractions | iProX/ProteomeXchange deposit "Proteome of Chinese Breast Cancers (FUSCC-Shao Lab)" (PXD042886; Nat Cancer 2024, PMID 38347143). One SDRF row per `..._TMT_60minDDA_b<N>_<F>.mzML` fraction with `comment[label]=TMT` and no channel column. The only deposited analysis file `ratio_matrix_original.csv` labels its columns by fraction×reporter only (`F1_127N`…`F34_134N`) — channels are named, samples are not; which reporter carries which sample is stated nowhere in the deposit or the paper |
| PXD041263 | TMT10plex/11plex (126C–131C), 10 growth conditions + pooled reference, 96 IEX fractions × 2 reps | CoFrac-MS: each `.raw` is one pooled IEX fraction carrying all 11 reporter channels (TMT10plex 126C–131N + TMT11plex 131C per deposited `mqpar_Rep1.xml`; paper §4.8 pools the same fraction from all 10 culture conditions plus an 11th combined-reference plate). The SDRF keeps only per-replicate/per-run source names (`Sample_1` Rep2 ×80, `Sample_2` Rep1 ×96, `Sample_3…18` reruns ×16) all labelled `TMT10plex`, so no row says which channel carries which condition. The exact channel→condition assignment is not stated in the paper (PMID 37248827, DOI 10.1002/pmic.202200404), its supporting info, the PRIDE deposit (no design/sample sheet), or the GitHub analysis repo (`AhmedYoussef95/Ecoli-dynamic-interactome`), whose MaxQuant-formatting script takes the condition order from the user |
| PXD038663 | TMT6plex, 6 channels per `.raw`, channels unmapped | Immunopeptidomics of 4 AML lines ± AZA with 3 biological replicates (Leukemia 2024;38(5):1019–31, PMID 38627586). Methods label with TMT6-plex but give no channel→sample table ("all methods … reported in supplemental data"). The deposit (30 `.raw` + 30 `.mgf` + PEAKS `.mzid.gz`, names like `…_Ctl_Aza_TMT_3reps_separateinjections…`) holds no design sheet, and the submitted community SDRF — identical to this repo's copy — keeps one row per `.raw` labelled `TMT6PLEX` / `TMT`, each a single source, with no reporter-channel column |
| PXD021982 | TMT10plex, 3 biological-replicate pools (Bat_1/2/3) | All 32 rows (one per high-pH gel fraction `.raw`, `20171110_RS_AI_Bat_N-{I,II,III}_{7..50}%`) carry `comment[label] = TMT10plex` reagent only — **no reporter channel and no channel→sample map**. The PRIDE project returns 404 (no files/protocols accessible) and no publication assigns a channel: the only PaKiT03 quantitative-proteomics paper (Mok 2015, Proteome Sci 13:25, PMID 26535029) used DIGE + iTRAQ, not TMT10plex. Channel→sample map is not recoverable |
| PXD036219 | TMT10plex, 1 pooled run (10 GdmCl concentrations of one E. coli lysate) | PRIDE protocol (Metallomics 2023, DOI 10.1093/mtomcs/mfac098): 10 aliquots of the same E. coli lysate were reacted with GdmCl at 0–3 M, each TMT10-Plex labelled, then pooled into one final sample run as the single deposited `.raw` (`ID39667_01_901B_5109_082818.raw`). The deposit carries no design sheet, and neither the paper, its supplementary tables (S1–S6 are per-protein midpoint/result lists), nor the deposit state which TMT reporter channel carries which GdmCl concentration |
| PXD035711 | TMT10plex, 10 denaturant states (same lysate) | PRIDE `sampleProcessingProtocol` and the paper (Metallomics 2023, 15(1):mfac098, PMID 36549662) describe a SPROX analysis: 10 aliquots of one E. coli lysate reacted with 0.25–2.5 M GdmCl, each TMT10-Plex labelled and pooled into one run. The 3 `.raw` files (`20200911_Ecoli_FC_SPROX_enriched_01/02/03.raw`) are pooled 10-plex runs of the same lysate; the exact reporter channel→GdmCl-concentration map is not stated anywhere |
| PXD019291 | TMT 6-plex, ap1 mutant vs wild-type pollen | PRIDE declares quantification `TMT`; the deposited `sampleProcessingProtocol` is the generic commercial "TMT kit/iTRAQ kit" template and names no channels or sample assignments. The deposited MaxQuant output (`txt.rar`) quantifies `Reporter ion MS2` with 6 TMT reporter channels in each of the 4 high-pH fractions (`S9588TPST_Fr1–4.raw`), so every `.raw` holds all 6 labelled samples. Sources in the SDRF are run/fraction names only (`Sample 1..4`) with `comment[label] = TMT` and no per-channel map. The paper (He et al., *Development* 2021, 148(6):dev196378, PMID 33658224) is paywalled with no accessible supplementary or external layout deposit; the exact channel→sample map (ap1 mutant vs WT × replicate) is not stated anywhere recoverable |
| PXD035693 | TMT6plex, 3 sets × 9 fractions (27 `.raw`) | WT vs ΔydiV (STM1344) Salmonella grown in simulated host environment medium; PRIDE `sampleProcessingProtocol` states "Each individual subject was labeled with a unique reporter" (TMT6plex) then pooled, but names **no reporter channel for any sample** (WT vs ΔydiV × condition × replicate). Deposit `mqpar.xml` declares only `TMT6plex-Nter/Lys126-131`, and the MaxQuant result zips report channels as `Reporter intensity 0-5`; the paper (Microbiol Spectr 2023, PMID 36749049) supplementary is figures-only and the Data Availability cites only PXD035693. SDRF keeps run-level sources `Sample_1..27`, one row per fraction `.raw`, with no per-channel map |
| PXD031800 | TMT16plex, PISA (16 temperature points pooled per run) | PISA / thermal-proteome study: the deposit protocol pools the 16 temperature points (43–59 °C) of each gradient into a single TMT16-labelled sample that is then fractionated into the 12 deposited `.raw` (a24572–a24583). The SDRF keeps one row per `.raw`, all labelled only with the reagent `TMT16plex` and **no reporter channel**. The paper (Proteomics 2022; PMID 36082775, DOI 10.1002/pmic.202100254) states the per-experiment layout only in prose/figures (E. coli: 4×PISA + 4×abundance per growth phase; Hek293T: 5×PISA + 3×abundance) with no channel-number→temperature/condition table, and the accessions it cites in Data Availability (PXD031756, PXD031754) are not in PRIDE, so no per-file channel→sample map is recoverable |
| IPX0005271000 | TMT10plex, colon cancer (proteome/phospho) | iProX-hosted, renamed from PXD038081. One row per acquisition (`0709-TMT2-N.raw` …): intrinsically label runs are pool-level `MMDD-TMTk-n` injection names that match the paper's CRC-Proteome batch numbering (PRO-1,2,3,4,6,…,19) and its 15 high-pH fractions, but the SDRF's 270 TMT rows carry `comment[label] = TMT` with **no reporter channel**. The paper (MCP 2023, PMID 36934880, DOI 10.1016/j.mcpro.2023.100532) gives per-batch TMT-126..131→sample maps in its supplementary `mmc1.xlsx`, keyed to clinical T#/N#/IS/NA IDs, but the iProX deposit is login-walled with no sample/design sheet tying a `.raw` to a specific channel, and the deposit's own label-free sample names (`ZR-P*`, `ZR-PHOS*`, `ZR1-18`, `CCY1/2`) do not appear in the paper. Which reporter carries which tissue/patient within each run is therefore not stated anywhere recoverable from the deposit |
| PXD030690 | iTRAQ 8-plex, 10 runs | The E. coli PeptideAtlas build (Jachmann et al., bioRxiv 2025.09.11.675345) lists PXD030690 as its only iTRAQ experiment, tagged `K12_DMP_0mg-80mg_itraq` (10 runs, Q Exactive, K-12): a two-condition (0 vs 80 mg/L dimethyl phthalate) comparison. Every `.raw` is annotated with the bare label `ITRAQ` and the iTRAQ8plex (`UNIMOD:730`) modification but collapses the multiplex to one row of identical "biological replicate 1" characteristics — a pooled iTRAQ run treated as one sample with no channel→sample map. Source: Chen et al., *Environ Sci Pollut Res* 30:13702 (2023), PMID 36136186; PRIDE project PXD030690 returns 404, so the channel map is not recoverable |
| PXD037434 | TMT, plex not resolvable (10 high-pH fractions of one pooled run) | PRIDE `sampleProcessingProtocol`: "labeled using Tandem Mass Tags (TMT)… Labeled peptides from different culture samples were mixed, and fractionated by High pH Reversed-Phase Peptide Fractionation Kit". The 10 `.raw` (P20210201029_F1..F10.raw / P20210101029_F5,F10.raw) fed one Proteome Discoverer result (`01029_F.msf`) and are slices of the pooled TMT run; the paper (Biotechnol Biofuels Bioprod 2023, PMC9854199) quantifies 5 conditions × 3 biological replicates = 15 samples (T7-d3, T7, T15, T15-LN, T25). Which reporter carries which condition is stated nowhere (no design table in the paper, its figures-only supplementary, or the deposit), and the plex is not resolvable (10 fractions vs the 15 described samples) |

| PXD003863 | TMT6plex, 6 samples (3 acetate + 3 glucose) | PRIDE `sampleProcessingProtocol`: E. coli MG1655 grown on acetate vs glucose, each condition in triplicate; "the six samples, each labeled with one TMT-reagent, were pooled and separated by 2D-LC" (10 pooled fractions × 4 replicates + 2 optimisation runs = 42 raw files). Each `.raw` is a pooled TMT6 run; the SDRF keeps fraction-run sources (`Ecoli_Acetate_1..4`, `Ecoli_Glucose_1..3`) with only a reagent-level `comment[label]` (`NT=TMT6plex`), no reporter channel. The exact reporter→replicate map is stated nowhere: not in the paper (main text and HAL full text hal-01601640), not in the deposit (raw/result files only, no sample sheet – the deposited `PXD003863_community_annotated.sdrf.tsv` has the same shape), nor in any external repository |
| PXD080484 | TMT10-plex, 6 pools (2477 Sets 1-2 on Fusion; 2739 Sets 1-4 on QEHF), septic/pancreatitis day 1 + day 4 + controls | Primary study Clin Proteom 2025 (PMID 40885913, DOI 10.1186/s12014-025-09556-2; reanalysis Sci Rep 2026, DOI 10.1038/s41598-026-70106-3) labels each sample with TMT10plex and pools into 10plex runs; PRIDE `sampleProcessingProtocol` states "Labelled samples were combined into pooled 10plex samples". Each `.raw` is a bRP fraction of a pooled 10-plex, so it holds all 10 channels, but the SDRF keeps one row per fraction with all `comment[label]=TMT 10-plex` and pool-level source names (`pooled human plasma TMT sample (Fusion_170109)/(QEHF_180306)/(QEHF_180307)`) — no per-channel row. The deposited `2477_2739_Sample_annotation.xlsx` and PD result tables map sample→set→group only and name no TMT reporter (126-131); the exact channel→patient map is not stated anywhere. The SDRF also covers only 98 of the 118 deposited `.raw` files |
| PXD059754 | TMT10plex, 8 channels per run | PRIDE `sampleProcessingProtocol` labels each virus/bacteria sample (coliphages MS2, ΦX174, T4 chlorine-treated at various times, each spiked with 0.1 µg HA internal standard) with TMT-10plex channels 126, 127N, 127C, 128N, 128C, 129N, 129C and 130N, leaving 130C and 131 empty. The SDRF is one row per `.raw` (19 rows) all `comment[label]=NT=TMT10plex` with run-level sources (`MS2_4`, `PhiX174_3`, `T4_1`, `Ecoli_2` …) spanning several distinct runs (chlorine time series for MS2/ΦX174/T4, E. coli labelling tests M0/M1/M2, MS2 dynamic tests). The deposited MaxQuant `experimentalDesignTemplate.txt` files are blank and the result tables name channels only generically (`Reporter intensity corrected 1..10 MS2`); which of the 8 channels carries which chlorine treatment time point / sample is not stated anywhere and not recoverable from `.raw` names |
| PXD057818 | TMTpro 16-plex, clinical (20 volunteers × 5 diets × 5 time points) | Nutrition-intervention study "Temporal dynamics of the proteomic response to five diets in 20 volunteers" (BMC Med 2026, DOI 10.1186/s12916-026-05331-8). All 974 rows carry `comment[label]=NT=TMT16plex` but **no reporter channel**, and every source name is collapsed to the project title (a single distinct source name) — no per-batch or per-channel sample identity. The paper's supplementary "batch design" sheets (MOESM4) list only 14 of 16 sample channels, use conflicting layouts ("batch design1" vs "batch design1调整后"), and their batch numbering (1–36) does not align with the raw `b<N>` files (b2–b36, with plasma and urine fractions sharing the same `bN`), so no authoritative channel→volunteer×diet×time-point map can be tied to the deposited files. PXD057818 is not present in PRIDE |
| PXD050093 | TMT10plex, 2 experiments × 8 pooled samples | eLife 2024 (PMID 39714909). Deposit protocol labels CRISPRi oriC cells (SJ_XTL676, "1N-rich") at 0/120/180/240/300 min and CRISPRi ftsZ cells (SJ_XTL229, "multi-N") at 0/60/120 min with TMT10plex in two independent experiments, but assigns **no TMT reporter to any sample**. The 18 `.raw` files are a mix of 8 pre-fractionated pools (`MILA001_ECOL003_Bulk_TMT002_FL2_TMT001_f1…f8`) and 10 unfractionated `FL20017xx` files (incl. two timestamped re-runs of `FL2001782`/`FL2001783`); no sample sheet, `experimentalDesignTemplate.txt` or `evidence.txt` (the file the companion analysis notebook, github.com/mikechucklanz/Proteome_size_scaling_Ecoli, needs to split Experiment 1 vs 2) is deposited, so neither the channel→sample nor the file→run map is stated or recoverable. The notebook only implies MaxQuant channels 1–3 = multi-N and 4–8 = 1N-rich by channel order, not an explicit reporter→time-point assignment |
| PXD049970 | TMT6plex (per SDRF) / 10-plex TMT reagents | J Proteome Res 2024 (PMID 39382319, DOI 10.1021/acs.jproteome.4c00158, Fig 5): one pooled E. coli/BSA CP-HCP interference sample measured with the three SPS-MS3 methods `std` (full reporter range), `sht` (narrow-range), `hia` (narrow-range + high AGC). Deposit `sampleProcessingProtocol` names only three channels — TMT126 interference (BSA mock therapeutic, no E. coli), TMT128N target detection (0.05 µg E. coli + 25 µg BSA), TMT131C carrier/BOOST (25 µg E. coli); the remaining reporter channels are unassigned and no design sheet or per-channel sample map is deposited, so neither raw can be expanded to its full channel set. The SDRF keeps only `Ecoli_1/2/3` sources treated as three single samples with `comment[label]=NT=TMT6plex` and no channel column. (Instrument in the raw header is Orbitrap Eclipse, not the recorded Orbitrap Fusion.) |
| PXD046017 | iTRAQ, 6 labelled samples (3× ME5012 + 3× MG1655) | Deposit `sampleProcessingProtocol` states ME5012 and MG1655 were provided with three replicates and "labeled individually with iTRAQ reagents", pooled and SCX-fractionated; the paper (Front Microbiol 2023;14:1304874, PMID 38116529) gives no reporter-channel numbers. The 10 deposited `.raw` files (`22P2222_1..10`) are SCX fractions of that single pooled run, so each holds all channels, yet the SDRF keeps one row per fraction named only `ME5012_1..10` with `comment[label]=iTRAQ` (no plex, no channel). The exact channel→sample (ME5012 vs MG1655 × replicate) map is not stated in the paper, its supplementary, or the deposit |
| PXD043121 | TMT6plex, 6 samples (3× *Pteropus alecto* PaLung + 3× WI-38), 5 fractions | The 5 `.raw` (`20151121_RS_JK_BTT_10/17_5/25/30/50%.raw`) are the 5 high-pH reverse-phase fractions of ONE pooled TMT-sixplex run: the method (eLife 2024, e94007, PMC11262796) labels 6 mitochondrial samples (bat PaLung P1–P3, human WI-38 W1–W3) with TMT6 then fractionates into 10/17.5/25/30/50%. The SDRF keeps only bat-`Pteropus_alecto_fibroblast` rows (all `comment[label]=TMT6plex`, no reporter) and omits the human WI-38 samples. No reporter-channel→sample map is stated in the paper/supplementary, and no sample sheet exists in PRIDE (no record) or jPOST (JPST001821) |
| PXD015854 | TMT10-plex, single multiplex run | PRIDE `sampleProcessingProtocol` pools TMT10-labelled mouse LT-HSC samples (2500 cells each) into one nano-LC-MS/MS run on a Q Exactive Plus; the single `.raw` (`20180426_01_Qp1_HooiMinTan_TMT.raw`) holds all 10 reporter channels. The paper (Leukemia 2020, PMID 32555370) shows only a S100A6WT-vs-KO volcano plot with no TMT design table, and the deposited Proteome Discoverer `.msf` names the channels only as `file - [126 … 131]` with empty factors (no KO/WT or replicate assignment). Deposit holds exactly one `.raw` (plus `.mzML`, `.msf`, community SDRF); the exact channel→sample map (S100A6 KO vs WT × replicate) is not stated anywhere |
| PXD013673 | TMT10plex, 2D-TPP (10 temperatures × 4 drug concentrations + vehicle) | PRIDE `sampleProcessingProtocol` labels samples with TMT and the paper in which the data are deposited (Martin et al., Cell 2020, PMID 32497502; bioRxiv 2020.03.12.984229) describes 2D-TPP on E. coli `lptD4213` over 10 temperatures and four SCH79797/trimethoprim concentrations plus vehicle, in whole cell and lysate. Each fraction `.raw` holds all 10 TMT channels (2 temperatures × 5 conditions); file names encode only drug, whole cell/lysate, T-set (T1T2…T9T10), replicate and fraction, so which reporter carries which temperature/concentration is not stated and not recoverable from the deposit or the paper |
| PXD013106 | TMT6plex, compartment-specific (soluble vs microsomal) | Deposit and paper (Saul et al., Front. Pharmacol. 2019, PMC6561313) label 6-plex TMT with channels 130/131 as internal standards pooled into two TMT sets (one soluble, one microsomal); the SDRF keeps only run-level sources (`differentiated MonoMac6 submitted TMT set 1-4`), one row per fraction `.raw`, with `comment[label]` naming the reagent only (no reporter channel). Which of channels 126–129 carries which sample (miR-328 KD vs control × replicate × subcompartment) is not stated anywhere |
| PXD011180 | TMT6plex, 6 channels per phase, × biological triplicate | Two TMT 6-plex experiments (stationary and exponential phase); the methods (Text S1, mBio 2020, PMC7373196) state the design as WT, rnc-14, rnc-38, hfq plus two pools per phase, but never which TMT reporter (126–131) carries which strain/replicate. PRIDE `sampleProcessingProtocol` labels every fraction `.raw` with `TMT6plex` (reagent only, no channel); Table S2 gives only per-replicate gene fold changes. No sample sheet or channel map is deposited or published |
| PXD010802 | iTRAQ 8-plex, THC hippocampus | PRIDE `sampleProcessingProtocol` and the paper (Beiersdorf et al., JCI Insight 2020;5(23):e135418, PMID 33141759) state 8-plex iTRAQ runs (three 8-plex chips per P48/P120 age group, treatment groups vehicle / 1 mg/kg / 5 mg/kg THC plus a vehicle reference per chip). The SDRF keeps one row per fraction `.wiff` with no per-channel sample map; the deposited/community SDRF, paper, and supplemental material state **no channel→sample assignment** anywhere. Note: the original SDRF labelled these rows `iTRAQ 4plex;AC=MS:1002010`; the deposit is 8-plex and `MS:1002010` is a TMT term, so the label is corrected here to `iTRAQ 8-plex;AC=MS:1002012` while the collapsed (pooled) row structure is retained |
| PXD009674 | iTRAQ, plex not stated (sample protocol says "three different isobaric iTRAQ reagents", search protocol says "iTRAQ 4plex") | E. coli treated with 5 µg/mL AgNPs in light vs dark for 30 min vs 1 h (four conditions), peptides pooled per group and labelled; each `.raw` is one reverse-phase SCX fraction of a pooled iTRAQ set. The 25 rows keep only fraction-run sources (`Ecoli_1`…`Ecoli_25`) with `comment[label] = NT=iTRAQ` (no plex number, no channel). The paper (mSphere 2019, PMID 31043515) and its supplementary (figure images only) never state which iTRAQ reporter carries which condition, and the deposit is internally inconsistent about the plex; no sample sheet or channel map is deposited or published |
| PXD009265 | TMT6plex, single representative run | Reanalysis/benchmark project (Noble et al., "Combining high resolution and exact calibration…"): `Sample1` is ONE representative pooled TMT6 malaria run (`v07551_UofF_malaria_TMT_13.RAW`) from Pease et al. 2013 (J Proteome Res 12:4028–4045, PMC5292867). The deposit carries only three benchmark files (one per source project) plus peak lists/DBs/scripts, not the full malaria study. The paper labels "duplicate samples for each stage (1 mg per TMT channel)" with six TMT reagents (2 × ring/trophozoite/schizont) but does not name which reporter (126–131) carries which stage, and no per-channel sample sheet is deposited. Channel→stage map is not recoverable from this deposit; not expanded (would fabricate a 6-channel map for a single benchmark `.RAW`) |
| PXD008339 | TMT10plex, 10 samples, Total + phospho fractions | PRIDE `projectDescription` labels samples 1–4 Control, 5–7 at 0.25× MIC ceftazidime and 8–10 at 0.5× MIC, then pools the TMT ten-plex and analyses Total and TiO2 phospho-enriched fractions. Each `.raw` fraction therefore holds the full pooled 10-plex. The exact reporter→sample (TMT126–131) map is not stated anywhere: not in the paper (Harris et al., Front. Microbiol. 2018 9:2026, PMID 30233517) or its supplementary, nor in the deposited `mqpar.xml` or MaxQuant results (channels appear only as `Reporter intensity 0–9`) |
| PXD006895 | TMT10-plex, 10 channels pooled per HiRIEF fraction `.raw` | SubCellBarCode subcellular-fraction study (5 cell lines: NCI-H322, HCC827, A431, MCF7, U251; Orre et al., Mol. Cell 2019, PMID 30609389). Each HiRIEF fraction `.raw` carries one full TMT10 set, so the 10 channels are the subcellular fractions of a cell line's TMT set; the SDRF keeps one (fraction-file) row per `.raw` with only a reagent-level `comment[label]=TMT 10-plex` and pool-level sources (`HCC827 subcellular fractionation`, `H322 subcellular fractionation`, `A431 subcellular fractionation`, `not available subcellular fractionation`, …), so no channel is tied to a subcellular fraction. The deposit protocol names the fractions (FS1, FS2, FP1–3) and the processed data collapse the 10 channels to these 5 coded fractions in duplicate (A/B), but which channel carried which fraction in each of the many TMT sets is not stated in the deposit, the ScienceDirect/PMC papers, or the SubCellBarCode R-package, and is not recoverable from file names |
| PXD003706 | TMT6plex, 3 sets (one species each) × 6 samples (3 stationary + 3 exponential replicates) | PRIDE `sampleProcessingProtocol`: "Each TMT6plex set consisted of one species with three replicates of stationary phase and three replicates of exponential growth phase", pooled per set and HiRIEF-fractionated into the `Rui_JPDM{01-06|07-12|13-18}_..._frNN.raw` files. The deposited Proteome Discoverer result files (`*_prots.txt`, `*_psms.txt`) quantify reporters only by the generic channel names 126–131, and the paper (Muthusamy et al., *Environ Microbiol* 2017;19:2301–2319, doi:10.1111/1462-2920.13725) reduces the data to per-sample `exp1-3`/`stat1-3` columns without assigning any specific reporter channel to a replicate. No sample sheet is deposited; the exact reporter→replicate map is not stated anywhere |
How this was checked: each SDRF's `comment[label]` was compared with PRIDE's
quantification method, the sample and data processing protocols, and the deposited
file names.

Resolution: re-annotate with one row per channel from the channel-to-sample map.

## Major: unresolved sample-identity conflict between raw header and deposit

Category: `sample-identity-conflict`. The original instrument acquisition path recorded
in the Thermo `.raw` file header names a different patient or tissue-source code from
the deposited file name and clinical/repository metadata, without independent genotype
or chain-of-custody verification. The SDRF retains the deposited identifiers for
traceability and flags the affected runs with
`comment[exclude from patient-level analysis] = yes`. A pipeline performing
patient-level clinical or genomic integration should exclude the listed runs until
sample identity is independently resolved.

| Dataset | Affected runs | Intact runs in the SDRF | Conflict | Exclusion flag & evidence |
|---|---|---|---|---|
| MSV000079166 | 45 (3 samples × 15 fractions): `TCGA-AG-3580-01A-22_W_VU_20121224_A0218_8C_R_FR01.raw`–`TCGA-AG-3580-01A-22_W_VU_20121225_A0218_8C_R_FR15.raw` (15), `TCGA-AG-A01W-01A-23_W_VU_20121115_A0218_6C_R_FR01.raw`–`TCGA-AG-A01W-01A-23_W_VU_20121116_A0218_6C_R_FR15.raw` (15), `TCGA-A6-3807-01A-22_W_VU_20121019_A0218_4I_R_FR01.raw`–`TCGA-A6-3807-01A-22_W_VU_20121020_A0218_4I_R_FR15.raw` (15) | 1,380 (87 cases, 92 aliquots) | Deposited names and PDC000111 assign `TCGA-AG-3580-01A`, `TCGA-AG-A01W-01A`, and `TCGA-A6-3807-01A`, whereas internal Thermo `.raw` sequence paths carry `A0218_8C-AG-A01J-01A-22_...` (cohort participant `TCGA-AG-A01J`), `A0218_6C-AG-A01N-01A-23_...` (cohort participant `TCGA-AG-A01N`), and `A0218_4I-AG-3807-01A-22_...` (tissue-source code `AG-3807`). | `comment[exclude from patient-level analysis] = yes` on all 45 conflicting rows (`no` on the other 1,380). Originating CPTAC study integrates proteomics with patient-matched TCGA genomics (DOI `10.1038/sdata.2015.22`); no independent acquisition tracking or genotype concordance check is available in MassIVE or PDC000111 to confirm which patient was measured. |

How this was checked: the original acquisition path stored in the Thermo `.raw` header
(`comment[original raw file name]`) was compared against the deposited MassIVE file name
(`comment[data file]`) and PDC000111 biospecimen/aliquot mapping across all 1,425 runs
of MSV000079166 (90 cases, 95 aliquots). All other 1,380 runs match on participant code.

Resolution: confirm sample identity from originating laboratory acquisition/preparation
records or proteogenomic genotype concordance; until then, exclude rows with
`comment[exclude from patient-level analysis] = yes` from patient-level clinical or
genomic analyses.

## Major: unresolved compound-identity conflict between design sheet and publication

Category: `compound-identity-conflict`. A deposited design file names a different compound
from the PRIDE title and protocol and the publication. The SDRF follows the title and the
publication. A compound-specific analysis should not use the listed runs until the
submitters confirm which molecule was applied.

| Dataset | Affected runs | Other runs in the SDRF | Conflict |
|---|---|---|---|
| PXD071931 | 9: `250327_Disha_BV2_1TAD1.raw` to `_1TAD3.raw`, `250327_Disha_BV2_3TAD1.raw` to `_3TAD3.raw`, `250327_Disha_BV2_U3TAD1.raw` to `_U3TAD3.raw` | 6 (DMSO, crizotinib) | `characteristics[compound]` and `factor value[compound]` say `compound 32` (PRIDE title and sample processing protocol; publication, kinome profiling results). The `drug treatment` column of the deposited `KinomeMetadata.xlsx` says `compound 22`. |

How this was checked: the deposited workbook was read and compared with the PRIDE record and
the publication. No source states how the two compound numbers relate.

Resolution: the submitters confirm the compound applied in the nine runs.

## Major: two runs whose replicate assignment is unresolved

Category: `unresolved-run-assignment`. The deposited file name and the sample description
inside the raw archive name different replicates. The SDRF follows the file name. A
pipeline should leave out only the runs listed here until this is resolved.

| Dataset | Runs | SDRF says | Raw archive says | What is at risk |
|---|---|---|---|---|
| PXD048053 (`PXD048053-preTAILS.sdrf.tsv`) | 2: `CMA_Human_cartilage_preTAILS1_Fr7.d.7z`, `CMA_Human_cartilage_preTAILS1_Fr8.d.7z` (4 rows) | CMA1 pre-TAILS replicate 1, fractions 2 and 4 | pre-TAILS3, fractions 2 and 4 | If the archive is right, fractions of two digests are combined and replicate 1 lacks fractions 2 and 4 |

How this was checked: `SampleInfo.xml` was read from the eight CMA1 pre-TAILS1 `.d.7z`
archives. The other six descriptions say pre-TAILS1. Peptide overlap between the deposited
search results cannot tell the two readings apart. The two runs were acquired from vial
positions `Slot2:28` and `Slot2:29`, not from those of the pre-TAILS3 fractions 2 and 4
(`Slot2:15` and `Slot2:17`), which does not show which digest they hold. A typing error in
the description is likely (replicate 1 has no other fraction 2 or 4), but no source says so.

Resolution: the submitters confirm the acquisition sample key.

## Major: one fraction split over two files that share the MS1 survey

Category: `split-acquisition`. One LC-MALDI fraction is deposited as two files, each with
its own MS/MS acquisition and both with the same MS1 survey. The SDRF gives both the same
fraction and replicate numbers, so the two rows of each label channel differ only in
`comment[data file]` and `comment[run identifier]`. `parse_sdrf convert-openms` does not use
`comment[run identifier]`: it gives both files the same fraction group, fraction and label.
A pipeline should treat the two files as one fraction and handle the shared MS1 spectra
explicitly (count them once), or leave both files out where it cannot represent this. They
are not two fractions or two replicates.

| Dataset | Files | Fraction | MS/MS job run | Shared MS1 |
|---|---|---|---|---|
| PXD002693 (`PXD002693-lysate.sdrf.tsv`) | `Spombe_try_i_P2F3R3_1_a.mzML`, `Spombe_try_i_P2F3R3_1_b.mzML` | 3 | a: 50 (spots 984 to 1097), b: 51 (spots 1097 to 1461) | job run 47, 490 spectra (spots 981 to 1470) in each file |

How this was checked: the spectrum ids (`jobRun`, `spotLabel`) and peak arrays of both
mzML files from the PRIDE FTP mirror were compared, and the SDRF was converted with
`parse_sdrf convert-openms`. The deposited search result `Spombe_try_i_P2F3R3_1.xml` lists
both MS/MS job runs.

Resolution: the fraction number needs nothing from the submitters; a pipeline has to handle
the two files together.

## Moderate: PRIDE instrument field contradicts the raw file

Category: `repository-instrument-mismatch`. PRIDE's project-level instrument names a
different model from the one recorded in the header of the deposited `.raw` file. The
SDRF records the model in the header.

| Dataset | PRIDE instrument | Model in `.raw` header | Evidence file | Note |
|---|---|---|---|---|
| PXD044136 | Q Exactive HF | Q Exactive Plus | `P20180400209_PP.raw` | Header states the full model field (`Q Exactive Plus - Orbitrap MS`) |
| PXD047407 | Q Exactive HF | Q Exactive Plus | `21082002_YYM_LASV-Z.raw` | Header states the full model field (`Q Exactive Plus - Orbitrap MS`) |
| PXD051024 | Q Exactive HF | Orbitrap Fusion Lumos | `20220810_ZKhan_sample_C.raw.raw` | The paper also states Q Exactive HF; needs confirmation by the submitter |
| PXD020164 | Q Exactive HF | Q Exactive Plus | all 22 `.raw` files | Header states the full model field (`Q Exactive Plus - Orbitrap MS`); the paper says only Q-Exactive |

How this was checked: the first 256 KB of each `.raw` file was read over HTTP from the
PRIDE FTP mirror and decoded as UTF-16-LE. The instrument model is written in the
file header.

Resolution: correct PRIDE's instrument field, or confirm with the submitter where
the header and the paper disagree.

## Moderate: SCIEX run deposited without its `.wiff`

Category: `wiff-scan-without-wiff`. A SCIEX run is written as a `.wiff` file plus a
`.wiff.scan` companion holding the scan data. The companion cannot be read without the
`.wiff`. In these deposits some runs have only the `.wiff.scan`, so the SDRF lists the
complete runs and leaves these out.

| Dataset | Runs without `.wiff` | `.wiff` in deposit | Example |
|---|---|---|---|
| PXD028310 | 42 | 125 | `PVJ11_R2.wiff.scan`: every `PVJ*_R2` run |
| PXD023168 | 6 | 184 | `20150516_ZT_IDA_059.wiff.scan` |
| PXD017052 | 5 | 3,322 | `EXP19072_2019v1ms068X1_A.wiff.scan` |
| PXD011198 | 1 | 126 | `171205_LDC_Hist_SWATH_blanco_14.wiff.scan` |
| PXD014800 | 1 | 316 | `RCB_SALSW_TB_E00193_V2.3.wiff.scan` |
| PXD028078 | 1 | 57 | `20200628_SWATH_LC172.wiff.scan` |
| PXD030354 | 1 | 88 | `IDA_PreIP_APP23_5.wiff.scan` |
| PXD030947 | 1 | 64 | `Bobby_masto_18bobby_masto_18_2_10.wiff.scan` |
| PXD032299 | 1 | 448 | `20200128_OvCa_Lemba_ECA_PosControl_2.wiff.scan` |
| PXD038003 | 1 | 72 | `Pool_neuron-derived_EVs_from_rheumatoid_arthritid_patients_1..wiff.scan` |
| PXD050920 | 1 | 58 | `200403DDA-HC8-5uL-150min-50msec.wiff.scan` |
| PXD061811 | 1 | 65 | `HippocampalProteomics_WT_uncond_2.wiff.scan` |

How this was checked: every `.wiff.scan` in the PRIDE Archive file listing
(`/pride/ws/archive/v3/projects/<PXD>/files/all`) was matched to a `.wiff` with the same
name, without the `.scan` suffix.

Resolution: the submitters deposit the missing `.wiff` files.

## Moderate: raw file of one run is missing and another run has its name

Category: `wrong-raw-file`. The deposit has a `.raw` file with the code of the run, but the
content is another run. The SDRF does not list this `.raw` file, so the replicate has no row.
A pipeline can use all rows of the SDRF, but should not add the listed `.raw` file.

| Dataset | Replicate without a row | Raw file that is not listed | Runs in the SDRF | Evidence |
|---|---|---|---|---|
| PXD024759 | 5_1_3 (missed abortion, 4% SDS, replicate 3 of 3) | `070218PNA_18_5_1_3.raw` (60,857,246 B) | 42 | The `.raw` header gives the original name `070218PNA_18.raw` and the date 2018-02-23. The file has 20,552 MS1 scans and no MS2 scan. The titles in the deposited peak list `191218PNA18_5_1_3.mgf` name `191218PNA18.raw`, which is not in the deposit. The MS1 scans of the `.raw` file contain the MS2 precursors of the peak list only at the level of chance (7.1%, control 8.1%) |
| PXD032918 | second injection of the succinyl-enriched TMT sample | `PTM_Lopit_rep2_Succinyl2.raw` (1,951,112,966 B) | 21 | The file is a copy of `PTM_Lopit_rep2_Succinyl1.raw`: the PRIDE checksum list gives the MD5 `8de84e03be25ef3aa652816773744a1f` for both, the sizes are equal, and the header of both gives the original name `PTM_Lopit_rep2_Succinyl1.raw`. The input table in the deposited search `PTM_Lopit_Succinyl_rerun_2022.msf` lists another `PTM_Lopit_rep2_Succinyl2.raw` (1,902,142,284 B, created on 2019-08-27) |

How this was checked: the `.raw` file was read in full from the PRIDE FTP mirror. The original
names in the headers of all raw files, and the first and last spectrum titles of all 44 peak
lists, were compared with the deposited file names. For PXD032918, the MD5 checksums from
PRIDE, the file sizes, the names in the headers and the input tables of the two deposited `.msf`
files were compared.

Resolution: the submitters deposit `191218PNA18.raw` (PXD024759) and the original
`PTM_Lopit_rep2_Succinyl2.raw` (PXD032918).

## Moderate: deposited SDRF is internally inconsistent

Category: `deposited-sdrf-inconsistent`. The SDRF was deposited by the submitter and is
kept as deposited. The deposit does not show which of the conflicting values is right.

| Dataset | Problem |
|---|---|
| PXD006439 | Sample 14 (2 rows) is cell line B16-F10 with disease `low metastatic potential`; the other 30 B16-F10 rows say `high metastatic potential`, and all B16-F1 rows say `low`. Either the cell line or the disease value is wrong for Sample 14. |

Resolution: confirm with the submitter.

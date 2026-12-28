# PXD004638 blocked

Reason: files-missing. No vendor raw data is deposited. Each of the five archives listed as RAW (cro1.zip, cro2.zip, cro3.zip, cro1mono.zip, cro2mono.zip) holds a single XML file of processed PLGS mass spectra (MASS_SPECTRUM, made by MergeFractions.exe from 5 fraction runs). The SDRF rules do not allow peak lists in comment[data file], and merged files cannot carry a per-fraction row.
Unblock: the submitter deposits the Waters .raw folders of the 25 acquisitions named inside the merged spectra (5 sets of 5 HILIC fractions), and states which culture and biological replicate each set comes from.

## Established
- Study: Syntrophus aciditrophicus strain SB (DSM 26646), crotonate-grown; PMID 27531911, doi 10.1128/mBio.01208-16, PMC4992975. LC-MSE (data-independent) on a Waters Synapt, label-free; the archive record names Synapt MS.
- Preparation and search: eFASP, trypsin, HILIC fractions; PLGS 2.5.2, two missed cleavages, 4% false positive rate, fixed S-pyridylethyl (C), variable oxidation (M); search database of S. aciditrophicus plus Methanospirillum hungatei.
- Run map recorded inside the deposit:
  - cro2: "2012-03-30 S aciditrophicus Crotonate - HILIC F01..F05 ... fullLoop 01.raw"
  - cro3: "2012-03-31 S aciditrophicus Crotonate - HILIC F01..F05 ... fullLoop 02.raw"
  - cro1: "2012-04-09 S aciditrophicus Crotonate - HILIC F01..F05 ... fullLoop 04.raw"
  - cro1mono: 140223_14RL121_{1A..5A}_1.raw
  - cro2mono: 140223_14RL121_{1A..5A}_2.raw
- cro1, cro2 and cro3 carry the same sample description (70 ug peptides, HILIC 5 fractions, 2012-03-29), which suggests repeat injections of one preparation.
- The 140223 runs sit in a folder named "Xevo raw data files", while the paper and record name only a Synapt. The instrument of these runs needs confirmation.

## Open
- That "mono" means pure culture and the other sets mean coculture with M. hungatei follows from the file names only.
- The paper reports duplicate cultures; no source maps the five sets to cultures.

## Sources tried
PRIDE record and file list; full text (Europe PMC); supplement (Text S1 and Table S1 read); central directory of each of the five archives; first part of each merged spectrum file and of each of the five *_IA_workflow.xml search outputs.

# PXD027333 - BLOCKED

**Project:** 4FGalNAz metabolic chemical reporter, IsoTaG glycoproteomics (Homo sapiens, Jurkat cells)
**Publication:** PMID 34931806, PMC8787749, doi:10.1021/acschembio.1c00818
**Reason:** no source found links the runs or TMT channels to the samples. Trypsin fractions (6 high-pH fractions, TMT 10-plex): no channel is assigned to any of the nine samples DMSO_1-3, GalNAz_1-3, 4FGalNAz_1-3 (supplementary Table S1). Cleavage fractions: nothing states which of the runs CF_1 to CF_9 holds which treatment or replicate.
**Unblock:** the submitters provide (1) the TMT channel to sample table, including what the tenth channel held, and (2) a raw file to sample table (treatment, replicate) for CF_1 to CF_9.

## What was checked

- PRIDE record and file list (https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD027333): 25 files. Raw files are 9 `201027L_..._mucin_CF_1..9.raw` and 6 `201118L_..._4F_TF_pH1..6.raw`; no design, sample-sheet or parameter file.
- Paper full text (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8787749/fullTextXML): Jurkat cells treated with Ac4GalNAz (50 uM), Ac34FGalNAz (50 uM) or DMSO for 3 d; TMT 10-plex on the trypsin fractions, six high-pH fractions. No channel assignment and no run names. The Figure 6 legend calls the protein quantitation label-free, unlike the Methods.
- Supplementary PDF and XLSX (https://pmc-oa-opendata.s3.amazonaws.com/PMC8787749.1/cb1c00818_si_001.pdf and cb1c00818_si_002.xlsx): Table S1 gives the nine sample names without channels or files; Tables S2 and S3 give peptides per metabolic label without file names.
- Deposited mzML headers (first 20 kB of each, https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/02/PXD027333/): the file names do not match the runs inside. `..._DMSO_VS_4F_TF_proteome.mzML` holds CF_1, `..._4F_..._light.mzML` CF_2, `..._DMSO_VS_Ac4_..._proteome.mzML` CF_3, `..._Ac4_..._light.mzML` CF_4, and `..._4F_TF_pH.mzML` CF_5. These names were not used to assign treatments.
- `201118L_SAM07622_BY88_4F_TF_pH.mzid.gz`: the part that was retrieved was read for search settings (trypsin, 2 missed cleavages; TMT6plex, carbamidomethyl, oxidation, deamidation). It names no channel-to-sample assignment. The four other mzid files were not read.
- The protocols cited by the paper (its references 34 and 35) were not read; they are earlier methods papers and do not describe this study's samples.

## Other points for a later annotation

- Instrument: PRIDE lists Orbitrap Fusion Lumos; the mzML headers read give Orbitrap Fusion (serial FSN20178).
- The trypsin (TMT) and cleavage (IsoTaG, 3:1 heavy/light probe) analyses should be separate SDRF files.

# PXD028429 - blocked

Reason: no source assigns the TMT 6-plex channels (126-131) of any run to a donor, timepoint or reference. The deposit holds raw files, FAIMS mzXML conversions and MaxQuant tables whose experiments are numbered 1-26 with no sample annotation; MaxQuant parameters and summary, raw-file headers, the Nature Medicine paper (PMC8799469) and its supplementary files give no channel map. All six channels carry reporter signal in every run, so no channel can be dropped.

Unblock: the submitters provide, for each of the plexes (run name tokens Covid19_1-4, Covid_5-6, Dex_TMT_1-4), the donor ID, timepoint (t1/t2) and cohort (or pooled reference) in each channel 126-131.

## Also open

- Sample numbers disagree: the paper's proteomics Methods give 9 COVID-19 non-dexamethasone, 4 dexamethasone and 6 bacterial ARDS; the PRIDE protocol gives 5, 4 and 6; Supplementary Table 2 lists 8, 6 and 6 donors with t1/t2 samples; Supplementary Table 1 reports viral proteins for donors p5, p6, p8, p23, p27, IDs that the cohort table does not use. Ten plex names would give 60 channel positions.
- MaxQuant searched three FAIMS mzXML files per plex for Covid19_1-4 (tokens _F_200630), but the matching raw files are not deposited. FAIMS raw files are present only for Covid_5 and Covid_6 (_F_200730).

## For a later annotation

- Search (parameters.txt, summary.txt in text.zip): MaxQuant 1.6.14.0, Trypsin/P, 2 missed cleavages, fixed Carbamidomethyl (C), variable Oxidation (M), Acetyl (N-term), Deamidation (NQ), TMT 6-plex reporter MS2, FTMS MS/MS tolerance 20 ppm. The paper and PRIDE text omit deamidation and quote 0.5 Da for fragments, which is the ion-trap setting.
- Raw headers: Orbitrap TMT6 MS2 methods; FAIMS off except the _F_ raw files (CV -40, -60, -80).
- Donor age, sex, ethnicity and outcome are in Supplementary Table 2 (MOESM3), usable once the channel map exists.

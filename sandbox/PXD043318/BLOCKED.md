# PXD043318 - blocked

Reason: no-channel-map. The nine laboratory-culture runs (FA256TQ_1.raw to FA256TQ_9.raw, inside FA256TQ.zip) are a six-channel reporter-ion experiment, and no source read says which channel holds which culture.
Unblock: the submitters provide the reporter reagent and a channel-to-sample table for the six channels (with culture condition and biological replicate), and say whether each in situ run is one bag or a pool of bags.

## What was established

- Paper: Wang C, Zheng R, Sun C. iScience 2024;27:110095. PMID 38947506, doi:10.1016/j.isci.2024.110095 (PMC11214288).
- Organism: Pseudodesulfovibrio serpens strain zrk46, isolated from deep-sea cold seep sediment. The PRIDE organism field (an environmental-samples entry for class Chthonomonadetes) does not match the paper.
- FA256TQ.zip holds 9 raw files. txt.zip is their MaxQuant 1.5.2.8 search: run type "Reporter ion MS2", fractions 1-9, reporter intensity columns 0-5 (six channels), Trypsin/P, 2 missed cleavages, carbamidomethyl (C) fixed, variable Acetyl (Protein N-term), Deamidation (NQ) and Oxidation (M), fragment tolerance 0.02 Da.
- The paper describes four laboratory conditions (basal medium; plus 20 mM Na2SO4, Na2S2O3 or Na2SO3). Four conditions do not determine six channels. No isobaric labelling was found in the paper's methods.
- FA257LQ_Control_Slot2-24_1_7534.d.zip and FA257LQ_Yuanwei_Slot2-25_1_7536.d.zip are the in situ comparison: Bruker timsTOF, TIMS-DDA, label-free, searched with MaxQuant 1.6.6.0 (txt2.zip) as experiments "Control" and "Yuanwei". Variable Oxidation (M) and Acetyl (Protein N-term), fixed carbamidomethyl (C), Trypsin/P, 2 missed cleavages, TOF fragment tolerance 20 ppm; 60 min nanoElute gradient.
- In the paper, "Control" is the culture in closed anaerobic bags and "In situ" the culture in dialysis bags, both kept 10 days in the cold seep. Reading "Yuanwei" (Chinese for "in situ") as the dialysis-bag group is an interpretation. Three bags were set up per group and one run per group was deposited; pooling is not stated.
- Instrument statements disagree: PRIDE lists Q Exactive HF, the paper Q Exactive Plus, and the two .d runs are timsTOF data. The FA256TQ raw headers were not read.

## Partial SDRF

None is provided. The two in situ runs could be described once the replicate or pooling structure is stated; on their own they would cover 2 of 11 runs.

## Sources tried

- PRIDE project record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD043318
- Full text from Europe PMC (PMC11214288).
- Supplement mmc1.pdf, from the Europe PMC supplementaryFiles archive: Tables S1-S3 cover physiology, fatty acids and genome; a text search found no proteomics design. The direct PMC download answered with a browser-check page and was not pursued.
- Deposit: txt.zip and txt2.zip (parameters.txt, summary.txt, proteinGroups.txt), the member lists of the zip files, and SampleInfo, submethods and HyStar method files of the control .d run. The deposited community SDRF was not consulted.
- The paper reports no original code and links no proteomics design repository; data are shared on request.

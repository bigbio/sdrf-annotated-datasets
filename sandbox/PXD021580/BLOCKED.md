# PXD021580 - BLOCKED

Reason: the deposit and the publication do not say which biological samples most of the 72 raw files belong to. The 29 not4-delta Not5-TAP runs cannot be assigned to samples or fractions, and the 6 ribosome-nascent-chain (RNC) runs are not assigned to samples.
Unblock: a run-to-sample table from the submitter giving, for every raw file, the biological sample (strain, purification), gel lane or size class (LMW/HMW) and slice number, and, for the six pl18065 runs, the bait or control antibody and whether they are fractions or separate samples.

## What is established

- SampleDescriptions.txt (PRIDE deposit) gives one short description per raw file: 35 Not5-TAP in wild type (pl12034), 29 Not5-TAP in not4-delta (27 pl12039, 2 pl12026 "test"), 2 aggregated proteins (pl14022), 6 "Purification of the RNC" (pl18065). See run_description_map.tsv.
- Table S4 of the paper (doi:10.1016/j.celrep.2021.109633) has a gel image of one lane cut into slices numbered 1-40 and a Scaffold report for pl12034 (wild type) only, with sample columns 1-22 and 24-40.
- Table S1 names the two aggregate runs: 2014_03_28_OT_PAA_82 is not5-delta and 2014_03_28_OT_PAA_84 is wild type. This contradicts SampleDescriptions.txt, which calls both "Aggregated Proteins in Not5 Delta".

## What is missing

- not4-delta: the Table S4 workbook has the headings "not4 LMW", "not4HMW" and "WT" but no table or run list for the not4-delta runs. The file names form two series (LM_200 to LM_213_1 and LM_300 to LM_311_1) plus two runs LM_106 and LM_131; nothing states which series is which sample, or whether they are separate preparations.
- Wild type: 35 runs are deposited while the report has 39 slice columns, and no source maps a run to a slice.
- RNC: Table S5 reports all six runs (C, D, E, G, H, I) as one combined column "RNase". The Methods describe an anti-Flag immunoprecipitation with an anti-Myc negative control, but no source says which runs, if any, are the control, or what C to I denote.
- Raw file headers (checked on a subset) carry only the sample code (for example pl12039_LM_300, pl18065_ZVillanyi_I9).

The two aggregate runs could be annotated on their own, but that would cover 2 of 72 raw files, so no SDRF was built.

## Sources checked

PRIDE record and file list, SampleDescriptions.txt, the article PDF (repository copy https://real.mtak.hu/131128/3/1-s2.0-S2211124721010767-main.pdf), supplementary files mmc1 to mmc6, raw file headers.

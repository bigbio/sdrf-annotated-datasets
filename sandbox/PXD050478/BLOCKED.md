# PXD050478: BLOCKED (9 of 109 runs)

## Reason
The TgCrk4 and TgCyc4 immunoprecipitations cannot be annotated without asserting a sample design that no source states.

Runs concerned: Crk4-IP-1, -2, -3; Crk4-Control-1, -2; cyclin4-IP_a, _b; Cyc4-Control-1, -2 (all .raw).

1. No source says whether the separate IP runs are independent biological replicates or repeated injections. Run suffixes and search-engine experiment names do not establish this.
2. Cyc4-Control-1.raw and Cyc4-Control-2.raw appear to be duplicates of Crk4-Control-2.raw and Crk4-Control-1.raw: same byte size, identical first 2.5 MB and last 3 MB, and the same internal acquisition name (20210202_ES_IP_R4-1 and -2). The full files were not compared. The Cyc4 search parameters list 20230302_RH-KU80_control-1 and -2 instead; those acquisitions are deposited as iRD1-control-1 and -2.

## Evidence checked
PRIDE record and file list; article full text (PMC11148040); Expanded View figures, peer review file, Datasets EV1-EV8 and SAINT source data; the four MaxQuant parameter files; summary tables of the three IP searches; embedded headers of raw files.

## What would unblock it
The authors stating how many independent immunoprecipitations were done for TgCrk4, TgCyc4 and their parental controls and which run belongs to which, and confirming or replacing the Cyc4 control files.

## What is kept
Three SDRFs for the other 100 runs (global proteome 48, phosphoproteome 48, TgiRD1 IP 4). They are partial, not a complete annotation of the dataset.

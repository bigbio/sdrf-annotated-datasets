# PXD006075: not ready for datasets/

The text below is the annotating agent's report.

# PXD006075: BLOCKED (no SDRF built)

Deposit: sugarcane (cv. CB38-22, RB855536), 0 vs 180 mM NaCl, label-free HDMSE, Synapt G2-Si (raw header; PRIDE says Synapt MS). 12 runs. Paper: PMID 28419154, PMC5395195.

## Why blocked
- The paper reports five biological replicates (one flask each) per condition. The deposit has three runs per condition, which the paper calls technical replicates.
- Waters _HEADER.TXT, Progenesis CSV headers and S1 Table agree: each condition is one injected sample (CB-0 = "Amostra 1", internal A1; CB-180 = "Amostra 3"; per the CSVs A4 = RB-0, A6 = RB-180), injected three times.
- No source read says whether that one sample is a pool of the five flasks or a single flask. The source identity cannot be asserted.

## Sources read
PRIDE record and file list; full text; S1 Table (Europe PMC supplementary zip); ProteinMeasurements.csv; _HEADER.TXT of several raw zips (the read was stopped by timeout before all 12).
Not examined: supplementary figures S1-S2.

## What would unblock
An author statement of whether each analysed sample is a pool of the five replicates (and of which) or one flask.

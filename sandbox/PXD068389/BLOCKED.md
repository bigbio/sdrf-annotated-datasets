# PXD068389 - BLOCKED (sulfur mustard-exposed human serum, timsTOF dda/dia/prm-PASEF)

Reason: replicates-unknown / metadata-missing. The deposited Run_overview.csv gives subject, sex, agent, concentration and acquisition type per run, but not the replicate structure or the meaning of several run codes, and the paper's Supporting Information could not be read.
Unblock: submitter supplies a run-to-sample table (biological vs preparation replicate, meaning of Exp4 codes EB/EE/NE, the three unmapped NE runs) or the Supporting Information tables (Tables S1-S4, S11) become readable.

## What was checked
- PRIDE record and file list: 146 raw .d.zip files, Run_overview.csv, DIA-NN_Reports.zip (eight parquet reports, not read).
- Paper (PMC13084624, Anal Chem 2026): 7 donors (4 M, 3 F); agents HD, Q, T at 5 mM, 50 uM, 5 uM; trypsin/Lys-C or ProtK; PEAKS (dda library), DIA-NN, Skyline (prm); timsTOF Pro 2. Supporting Information PDF not accessible (Europe PMC supplementaryFiles returned HTTP 500; ACS not fetched). PEAKS PTM table (Table S3) therefore unavailable, so searched modifications cannot be listed.
- GitHub Chemdrumz/Proteomics-SM (R code): not accessible from this session.
- Run_overview.csv: usable per-run subject/sex/agent/concentration, but:
  * Exp1 uses a single donor (488) with run names like 1-1, 2-3, 3-UCS, QC1S; paper calls similar samples "biological replicates" while the data are one donor; replicate numbers cannot be derived from names.
  * Exp4 samples EB/EE/NE (labelled Q, Untreated) are not defined anywhere accessible (elution/enrichment comparison?).
  * Deposited 6215/6216/6217 (NE_1-3) are not in Run_overview.csv; Run_overview lists 5456-5458 (50ppb) which are not deposited.
  * Run_overview is internally inconsistent for some rows (dda UC runs labelled 5000 uM; prm rows with 15 min runs labelled 25 min; concentrations 0.5/5.0 uM vs paper's 5 uM/50 uM).
  * Digest (trypsin vs ProtK), storage subbatch and HSA enrichment are only partly encoded in names.
- The runs form three analyses (dda library, dia, prm); no SDRF was drafted because sample identity and replicates cannot be fixed without inventing them.

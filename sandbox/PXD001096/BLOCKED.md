# PXD001096 annotation blocked

PXD001096 (bovine sperm plasma membrane proteomics by cell-surface biotinylation and subcellular enrichment, Kasvandik et al., Proteomics 2015, PMID 25603787, DOI 10.1002/pmic.201400297) is a label-free LTQ Orbitrap / MaxQuant 1.4.0.8 study. It has 16 deposited RAW files plus two MaxQuant result zips (`txt_enriched.zip`, `txt_total_lysate.zip`).

The run -> sample key is not available from any source I could read:
- **Paper:** closed access (Europe PMC: not in PMC, no full text). Only the abstract was read; it cites PXD001096 (so the record is linked to the right paper) but gives no run table.
- **PRIDE record:** the sample protocol is one line (viable-cell colloid prepurification, surface biotinylation, differential centrifugation, avidin capture, digestion). The data protocol says "all three biological replicates" but does not map them to files.
- **File names only:** the tokens `Eskur`, `Auxerre`, `gold` (probably bull/sample names), `A` / `E` (140210 series), `2xenrich_repl1/2` (130508/130524 series), `try` / `tryA` / `_2` are not defined anywhere. Which are biological replicates vs technical re-injections, which are enriched vs total lysate, and which sample is which animal would all be inferred. PRIDE also registers a single instrument (LTQ Orbitrap) that I could not check against a RAW header.
- **Deposited search outputs:** `txt_enriched.zip` / `txt_total_lysate.zip` (MaxQuant `txt`, likely `summary.txt` / `experimentalDesignTemplate`) could hold the experiment-name per RAW, but the PRIDE FTP folder (`ftp.pride.ebi.ac.uk`) timed out in the cloud browser on two attempts and the zips cannot be range-read from the shell (no network).

**Deposited-vs-annotated:** 16 RAW files deposited, 0 annotated.

**Evidence checked:** PX PROXI full record; PRIDE v3 project record and `files/all` (all entries carry PXD001096); Europe PMC core record for PMID 25603787; Wiley full text (fetch failed).

**To unblock:** read `summary.txt` / `experimentalDesignTemplate.txt` / `evidence.txt` Raw file + Experiment columns from the two txt zips (FTP reachable), or the paper Methods / supplementary table mapping RAW files to bulls, enriched vs total-lysate fractions and biological replicates.

# PXD049277 SDRF annotation report

## Study
Characterization of Bovine Leukemia Virus Env protein soluble ectodomain expressed in Drosophila S2 cells (PRIDE, Institut Pasteur de Montevideo, Uruguay). Paper: Tome-Poderti et al., Sci Rep 2024, "Characterization and application of recombinant Bovine Leukemia Virus Env protein", PMID 38806566, PMCID PMC11133380, DOI 10.1038/s41598-024-62811-8. Verified: its LC-MS/MS Methods state the dataset identifier PXD049277.

## Scope, evidence and decisions
Status: sandbox. 2 rows x 39 columns (2 RAW x 1 label-free channel). Templates ms-proteomics + invertebrates + cell-lines (v1.1.0 each).

Deposited vs annotated (PX/PROXI record, re-derived): raw files Env-1.raw and Env-2.raw (both annotated); Env-1.txt, Env-2.txt (search outputs), a Drosophila UniProt FASTA with Env, checksum.txt (not runs). PRIDE FTP directory and PRIDE API were unreachable (connection timeout), so the file list rests on the ProteomeCentral PROXI record only and the .txt search outputs could not be read.

STATED (paper Methods / PX record): sample is recombinant soluble BLV Env ectodomain (sBLV-EnvFm) expressed in Drosophila Schneider 2 cells (Cellosaurus Schneider 2, CVCL_Z232, verified live); medium Schneider's Drosophila medium + 10% heat-inactivated FBS + penicillin/streptomycin; tryptic peptides; UltiMate 3000 nanoLC, 90 min gradient, Q Exactive Plus (also PX record), DDA top 12; PatternLab V search vs D. melanogaster UniProt (June 2020) + Env + contaminants; precursor tolerance 35 ppm, PSMs filtered at 10 ppm, FDR <= 1% protein level; variable N-glycan modifications on N: Hex3HexNAc2 (+892.3173), dHexHex3HexNAc2 (+1038.3751), Hex5HexNAc2 (+1216.4229), Hex6HexNAc2 (+1378.4757), Hex7HexNAc2 (+1540.5285), Hex8HexNAc2 (+1702.5813). UNIMOD accessions verified live in OLS: Hex(3)HexNAc(2) 159, dHex(1)Hex(3)HexNAc(2) 1761, Hex(5)HexNAc(2) 137, Hex(6)HexNAc(2) 1465, Hex(7)HexNAc(2) 1480, Hex(8)HexNAc(2) 1504.

INFERRED / unresolved:
- What Env-1 and Env-2 are is not stated anywhere I could read. Treated as two independent samples (biological replicate 1 and 2, separate source names). They could instead be technical replicates of one preparation.
- The paper describes in-gel trypsin digestion only for the MALDI peptide mass fingerprinting; the LC-MS/MS paragraph just says "tryptic peptides". Enzyme Trypsin is therefore reasonable but the in-gel vs in-solution route for these two runs is unconfirmed.
- Modification list copied from Methods prose, not from the deposited search outputs (Env-*.txt not readable). Fixed carbamidomethyl is not asserted since neither Methods nor an accessible search file states it.
- The analyte is a secreted recombinant viral protein purified from S2 culture; S2 is annotated as the source cell line (cell-lines template), organism Drosophila melanogaster (host, matches PX record TaxID 7227). The BLV protein is not represented as an organism.

## Values left not available / not applicable
- not available: cell type, material type, developmental stage, strain (not stated; S2 clone/source vendor unspecified), dissociation method, fragment mass tolerance, reduction reagent, alkylation reagent (prep not described).
- not applicable: organism part and disease (cell line, no disease).
- Optional columns not stated were omitted (collision energy, fractionation, scan range).
- factor value[cell line] is a constant (no comparison exists in the deposit); included only to satisfy the factor-column convention.

## Conflicts
None found: PX record instrument (Q Exactive Plus) matches the paper. Raw-file headers were not inspected (no network access to FTP).

## Validation
parse_sdrf validate-sdrf --use_ols_cache_only passes for each of ms-proteomics, invertebrates, cell-lines (structural only; OLS dependencies absent). sdrf_review.py prints [OK].

## Review status
pending

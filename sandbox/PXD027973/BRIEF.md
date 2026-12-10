# PXD027973 SDRF annotation report

## Study
Expression, purification and characterization of bovine leukemia virus-like particles produced in Drosophila S2 cells (Frontiers in Virology 2021, doi 10.3389/fviro.2021.756559; the Methods cite PXD027973; the PX record itself still says "publication pending", so the link is by accession text, not by the PX record). Submitter: R. Duran, Institut Pasteur de Montevideo / IIBCE (Uruguay).

## Scope, evidence and decisions
sandbox: 3 rows (3 RAW x label-free), template set ms-proteomics + invertebrates + cell-lines declared on all rows.

Deposited (ProteomeCentral PROXI record; PRIDE FTP listing unreachable, "connection timeout" 3x): 3 RAW (`Replicate 1_181109_gag_Env_B.raw`, `Replicate_2_190213_Gag_2.raw`, `replicate_ 3_190313_Gag_3.raw`), PatternLab outputs `Replicate_1.txt`, `Replicate_2.txt`, `Replicate 3.txt`, and the search FASTA (`Drosophila_uniprot-proteome_UP000000803_20181031.T-R`). Annotated: all 3 RAW. File names are copied exactly as deposited (spaces, inconsistent case).

Sample: purified VLP2 (BLV Gag + furin-site-mutated EnvFm) from the stable Gag/EnvFm-S2 Drosophila S2 line, protein-free Insect Xpress medium, induced with 5 uM CdCl2 at 7.5e6 cells/mL, harvested after 7 days, 0.45 um filtered, 20% sucrose cushion. Gel band 35-80 kDa of a reducing SDS-PAGE, in-gel trypsin (Promega). nanoLC UltiMate 3000, Q Exactive Plus, DDA top12, MS 70K / MS2 17.5K. PatternLab 4.0.0.84 (SEPro), target-decoy UniProt D. melanogaster UP000000803 + Gag + EnvFm + 127 contaminants; variable Met oxidation and Asn glycosylation (Hex3HexNAc2 = UNIMOD:159; dHex1Hex3HexNAc2 = UNIMOD:1761), 10 ppm precursor, protein FDR <1%.

Decisions:
- Organism = Drosophila melanogaster (NCBITaxon:7227, verified in OLS) because the analysed material is produced in and searched against the fly proteome; PX lists only Bovine leukemia virus (11901). SDRF has one organism column, so the viral proteins are not represented as a second organism (flag for review).
- Cell line Schneider 2, CVCL_Z232 (Cellosaurus, verified live: D. melanogaster, Oregon-R, late embryo). The paper says only "S2"; the exact sub-line (S2-DRSC, S2-DGRC, ...) is not stated, so the parental entry is used.
- Three replicates: the paper says "three independent replicates" and the files are named Replicate 1/2/3, so biological replicate = 1/2/3 with technical replicate 1 (STATED by file names; whether they are independent VLP batches is inferred from the paper wording).
- Modifications from the Methods text (not from deposited PatternLab files, which could not be read). Oxidation UNIMOD:35, UNIMOD:159, UNIMOD:1761 verified in the local UNIMOD file shipped with sdrf-pipelines.

## Values left not available / not applicable
- not applicable: organism part, cell type, disease (VLP from a cultured line; no tissue or disease).
- not available: developmental stage and strain (the paper does not state; Cellosaurus gives embryo / Oregon-R for parental S2 but the sub-line is unknown); dissociation method and collision energy are absent from the Methods (HCD is likely on a Q Exactive but not stated); fragment mass tolerance; reduction and alkylation reagents (see conflict).
- Deliberately omitted columns: scan range, MS2 analyser (not stated).

## Stated vs INFERRED
Stated: organism/line/medium/induction, enzyme, instrument (paper and PX agree: Q Exactive Plus), DDA, 10 ppm, variable mods, three replicates. INFERRED: file-to-replicate mapping (from file names only); that all three RAW are the same VLP2 preparation (names "gag_Env_B", "Gag_2", "Gag_3" hint at possibly different constructs/preparations); sub-line of S2.

## Conflicts
- PX `modifications` lists "iodoacetamide derivatized residue" (MOD:00397), but the paper lists no fixed carbamidomethylation and describes no reduction/alkylation. Alkylation therefore left not available, and no Carbamidomethyl fixed mod asserted; PatternLab `Replicate_*.txt` search outputs or the raw files could settle this but were not read.
- PX species (Bovine leukemia virus) vs organism used here (D. melanogaster).
- PX lists no publication; the Frontiers paper was found by title search and verified by its PXD citation.

## Why sandbox
Raw headers, PatternLab outputs and the FTP listing were unreachable, so the file list rests on the PROXI record alone; the raw-to-preparation mapping, S2 sub-line and alkylation are unresolved. Validation: `parse_sdrf validate-sdrf` passes with and without each template (OLS dependencies absent: structural validation only, ontology terms verified by hand), `sdrf_review.py` prints [OK].

## Review status
pending

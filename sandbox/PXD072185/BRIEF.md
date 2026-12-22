# PXD072185 SDRF annotation report

## Study
Defining the essential genome of diverse phages with Phage Tn-seq (Kleffmann / Fineran, University of Otago, NZ). The deposit is the virion proteome of phage PCH45 (structural proteomics supporting the paper). PX record: publication pending, no DOI/PMID, so no paper was available; PRIDE v3 protocol text was the only Methods source.

## Scope, evidence and decisions
sandbox: 10 rows (10 RAW = 5 SDS-PAGE gel-lane fractions x 2 technical replicates), `17013_L2F{1..5}_{1,2}.RAW`. Deposited-vs-annotated: PX file list has 10 RAW + `17013_L2F.msf` + checksum.txt; all 10 RAW annotated. The FTP directory listing timed out, so the file list comes from the PX PROXI record (matches the "5 fractions x 2 replicates" text).

Stated (PRIDE protocol): purified PCH45 virions, 12% SDS-PAGE, lane cut into 5 fractions, in-gel trypsin, two technical replicates each, Ultimate 3000 nanoLC, LTQ-Orbitrap XL (PX field says generic "LTQ Orbitrap"; protocol text wins: MS:1000556 verified in OLS), PD + Sequest HT + Mascot vs PCH45 (MN334766.1) + SwissProt.
Organism: sample is the phage, not the host; Serratia phage PCH45 = NCBITaxon:2608368 (verified in OLS; the PX species field says host Prodigiosinella confusarubida NEWT:104623, not used).

INFERRED: label free (no label mentioned); DDA (default for LTQ-Orbitrap XL, not stated); biological replicate 1 (one virion prep implied); gel fraction numbering F1-F5 = fraction identifier 1-5 (order of molecular weight assumed from file names); modifications Carbamidomethyl (C, fixed) and Oxidation (M, variable) taken from PX modification terms (iodoacetamide-derivatized, hydroxylated residue); the `.msf` was NOT read, so fixed/variable status and other mods are unconfirmed.

Left `not available`: dissociation method, precursor and fragment mass tolerances (no source; msf unread). Not given at all: reduction/alkylation reagent, fractionation method column (gel-band cutting has no confirmed term). `organism part` and `disease` = not applicable (virion).

Template: ms-proteomics only (v1.1.0). Validated with parse_sdrf (structural only, OLS dependencies not installed) and sdrf_review.py [OK] (advisory: no factor value).

## Conflicts
PX instrument "LTQ Orbitrap" vs protocol "LTQ-Orbitrap XL": protocol used. PX species is host, sample is phage.

## Review status
pending

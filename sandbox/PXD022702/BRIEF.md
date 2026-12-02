# PXD022702 SDRF annotation report

## Study
Heat-treatments affect protease activities and peptide profiles of ruminants' milk (Leite et al., Front Nutr 2021;8:626475, doi 10.3389/fnut.2021.626475, PMID 33777990, PMC7987661; Methods state "PXD022702"). AgResearch / Massey, New Zealand. Endogenous milk peptidomics, Bruker impact II, PEAKS.

## Scope, evidence and decisions
Sandbox: 18 rows (18 deposited .baf raw runs x 1 label-free channel), 34 columns; templates ms-proteomics + vertebrates v1.1.0. Validates with parse_sdrf (each template; ontology step skipped, OLS deps not installed, accessions verified live in OLS) and sdrf_review.py [OK].

Design (STATED): 3 species (bovine, ovine, caprine) x 3 treatments (raw, 63 C/30 min, 85 C/5 min) x 2 fractions (whey, casein) = 18 runs, one run each. Run names encode species/treatment/fraction. Instrument impact II (paper + PX; MS:1002666), nanoUPLC, DDA, MS m/z 150-2200, precursor 10 ppm, fragment 0.05 Da, variable Oxidation(M), Phospho(STY), Deamidated(NQ) (paper, PEAKS). No enzyme (endogenous peptides) -> cleavage agent not applicable; no reduction/alkylation described -> not applicable.

Deposited vs annotated: PX record lists 18 .baf (raw), 18 .mgf peak lists (not annotated, not vendor raw), search.txt, checksum.txt. The PRIDE FTP listing and search.txt timed out in the cloud browser (twice), so the file list is from the PX record only and the modifications come from the paper, not the deposited search.

Values not available / not applicable: developmental stage, strain/breed = not available (paper gives no breed/age); dissociation method = not available (impact II is QTOF, CID presumed but unstated); fractionation method = not applicable; cell type = not applicable; reduction/alkylation = not applicable.

## INFERRED / open points
- biological replicate = 1 for every row: paper has n=3 batches per species but one run per condition is deposited; which batch (or a pool) was run is unstated.
- sex = female inferred from lactation.
- Whey/casein here are the acid-precipitation peptide fractions (pH 4.5), encoded in the source name only; factor value is treatment.
- .baf extension is Bruker vendor raw but not in the usual .raw/.d list.
- Disease = normal (healthy milk, unstated explicitly).

## Review status
pending

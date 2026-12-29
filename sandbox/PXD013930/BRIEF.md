# PXD013930 SDRF annotation report

## Study
Site-specific N-glycosylation of HeLa cell glycoproteins (Turiak et al., Sci Rep 2019, 9:14822, DOI 10.1038/s41598-019-51428-x, PMID 31616032). The paper cites PXD013930 in its Methods. The PX record also lists Sugar et al., J Mass Spectrom 2020 (DOI 10.1002/jms.4464) on bovine contaminants; it was not used.

## Scope, evidence and decisions
sandbox: 9 rows (9 raw .baf files x label-free). Templates ms-proteomics + human + cell-lines (all v1.1.0).

Deposited vs annotated: the ProteomeXchange record (PROXI JSON, scratch file list px_raw_files.txt) lists 12 raw .baf files. PRIDE FTP and the PRIDE API timed out, so the list was not re-derived from the archive. 9 are annotated. 3 are NOT annotated: 180703_MS1_std, 180703_MS1_supernatant, 180703_MS1_pellet. The paper describes label-free MS1-only quantification runs (m/z 300-3000, 1 Hz); no acquisition-method term (PRIDE:0000659 children are only DIA, DDA, PRM, SRM) fits an MS1-only run, and the required column forbids "not available" (validator error). Excluding them is INFERRED from the file name plus the paper; if the curators prefer, they can be added with a DDA value, which would be wrong.

Sample: Pierce HeLa protein digest standard (Thermo), stated in Methods. Annotated as HeLa S3 (CVCL_0058, per the campaign rule for the commercial Pierce digest; the paper itself only says "HeLa"). Sex female and organ uterine cervix / cervical adenocarcinoma taken from the HeLa S3 identity (same values as PXD061135); age not available. Bovine serum contaminants are not annotated as a species. Four sample states: untreated digest (std), acetone supernatant, acetone pellet (glycopeptide-enriched), pellet after PNGase F (deglyco). Source name per state; biological replicate 1 for all (INFERRED: single digest vial). Technical replicate numbers the distinct runs of one source (pellet has six runs: Prot, Brukerglyco, CE 200/30/35/40%).

Instrument: paper states Bruker maXis II (MS:1003004, verified in OLS); the PX record says maXis. Paper used. DDA (PRIDE:0000627) for all annotated runs: INFERRED for the Brukerglyco and 30/35/40/200 collision-energy runs, which the paper describes as inclusion-list driven low/high energy CID. Dissociation CID (MS:1000133).

Modifications: INFERRED, not read from the deposited search. Byonic xlsx outputs could not be opened (FTP down). Carbamidomethyl (fixed), Oxidation M and Deamidated N (variable) follow the PX modifications field (iodoacetamide derivatized, monohydroxylated, deamidated) and PNGase F chemistry. Byonic N-glycan modifications are not listed.

Left "not available": age; precursor and fragment tolerances (search files unread); ms1 scan range; collision energy values for the CE series (stated only as % of standard, 30/35/40/200, which does not fit the NCE/eV pattern); reduction/alkylation reagent columns omitted (DTT/IAA are in the chemicals list but their use is not stated). Cleavage Trypsin is INFERRED (tryptic digest standard).

Factor value[treatment] = sample state.

## Conflicts
maXis (PX) vs maXis II (paper): paper used. File-name meanings (std, Prot, MS1, 30/35/40/200) are not defined in the paper; mapped by inference.

## Validation
parse_sdrf validate-sdrf --use_ols_cache_only: no errors (OLS ontology validation unavailable in the shell, structural only). sdrf_review.py: [OK].

## Review status
pending

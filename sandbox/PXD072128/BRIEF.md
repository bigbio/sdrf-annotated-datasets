# PXD072128 SDRF annotation report

## Study
Plant-Derived Nanovesicles (PDNVs) from Ginkgo biloba Seeds (PRIDE; Pocsfalvi lab CNR-IBBR Naples / Papp, ELTE Budapest). Linked paper (found by title/authors/lab, NOT cited by the PX record, whose publication field holds only the dataset DOI, and PXD072128 not seen in the paper text read): Moubarak et al., Front. Bioeng. Biotechnol. 2026, DOI 10.3389/fbioe.2025.1715489 (Ginkgo seed PDNVs mitigate LPS-induced endothelial dysfunction).

## Scope, evidence and decisions
sandbox, 4 rows x 26 cols, templates ms-proteomics + plants (both v1.1.0).

Deposited vs annotated: PX record lists 4 raw runs (Gingko_PDNV_P100k_F1/F3/F6/F9.raw.zip; Waters .raw, zipped), 4 .mgf, 4 .mzid, checksum.txt. All 4 raw runs annotated (4 rows, label free). Paper: only P100k DGUC fractions 1, 3, 6, 9 were analysed by LC-MS/MS, consistent with the deposit. PRIDE FTP listing was unreachable (connection timeout, several retries), so the file list comes from the ProteomeCentral PROXI record only; extra undisclosed files cannot be excluded (low risk, the list is internally complete 4x raw/mgf/mzid).

Sample: seed homogenate of Ginkgo biloba (NCBITaxon:3311), P100k pellet of differential ultracentrifugation, separated by iodixanol density-gradient into 12 fractions; F1, F3, F6, F9 analysed. Each fraction is a distinct source name (not a fractionation of one peptide sample), biological replicate 1, fraction identifier 1; factor value[density gradient fraction] = F1/F3/F6/F9.
Technical: Waters Select Series Cyclic IMS Q-TOF (MS:1003184, matches PX), Acquity I-Class, CSH C18 1x150 mm, V-mode m/z 50-2000, low energy 6 V / ramped high energy 19-45 V, PLGS 3.0.3. RapiGest lysis, DTT 5 mM, IAA 15 mM, trypsin 1:100 overnight (all stated in paper Methods). Carbamidomethyl fixed from stated IAA (PX modifications field also lists iodoacetamide derivatized residue).

Left `not available`: dissociation method, precursor and fragment mass tolerance, developmental stage (seed maturity not stated). `disease` = not applicable (healthy plant material). Modifications beyond carbamidomethyl omitted because search settings (engine, database, variable mods, tolerances) are not stated in the paper and the deposited .mzid could not be read (FTP down); a variable Oxidation(M) is likely but UNVERIFIED.

Stated vs INFERRED: INFERRED = acquisition method DIA (alternating low/high collision energy MSE, no precursor selection; paper says only "untargeted"); sample-to-run mapping from file names F1/F3/F6/F9 matching the paper's fraction numbering; pairing of the paper with this PXD (title, lab, instrument and fractions match; PXD not cited in text read, page read only to ~100k of 158k characters).

Conflicts: the paper's gradient layer definitions for setup 2 differ between Methods and legends (irrelevant to the SDRF). PRIDE species/instrument agree with the paper.

SDRF file: PXD072128.sdrf.tsv. Validated with parse_sdrf (ms-proteomics, plants; structural only, OLS deps not installed) and sdrf_review.py [OK]. Verified live in OLS: NCBITaxon:3311 Ginkgo biloba, MS:1003184, PO:0009010 seed (term exists; value written as bare label). Other accessions (trypsin MS:1001251, DTT PRIDE:0000608, IAA PRIDE:0000599, UNIMOD:4, PRIDE:0000450) reused from PXD046383 and the skill, not re-queried (OLS rate-limited).

## Review status
pending

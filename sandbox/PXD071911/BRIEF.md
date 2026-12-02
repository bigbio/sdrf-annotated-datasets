# PXD071911 SDRF annotation report

## Study
Type B gelatin obtained from Nile tilapia (Oreochromis niloticus) scales: hydro-extraction (HGE) vs ultrasound-pretreated hydro-extraction (UGE). Triana-Jimenez et al., Pharmaceutics 2026;18(4):463, DOI 10.3390/pharmaceutics18040463, PMID 42076115, PMC13119067 (CC BY; Europe PMC text-mined the accession PXD071911, and the paper's data-availability statement names it).

## Scope, evidence and decisions
sandbox, 6 rows (6 deposited .d.zip x 1 label-free channel), label free, DDA-PASEF, Bruker timsTOF Pro 2 (PX record and paper agree; raw headers not read).

Deposited vs annotated: PX record lists 6 raw archives (1_HGE_1_S1-A8_1_2037, 1_HGE_2_S1-A9_1_2038, 1_HGE_3_S1-A10_1_2039, 2_UGE_1_S1-A11_1_2040, 2_UGE_2_S1-A12_1_2041, 2_UGE_3_S1-B1_1_2042 .d.zip), 6 same-stem search-output .txt files and checksum.txt. All 6 raw runs are annotated. The PRIDE FTP directory and the .txt files could not be opened (browser connection timeout on every attempt), so the file list comes from the ProteomeXchange PROXI record only.

Sample prep (stated, paper Methods): PreOmics iST kit, lysis/denaturation/reduction/alkylation in one step at 95 C, Trypsin + Lys-C 1.5 h 37 C, C18 clean-up. Evosep One, 60 samples/day, 8 cm x 100 um column; DDA-PASEF, m/z 100-1700, 1/K0 0.60-1.60, 100 ms cycle. Species Oreochromis niloticus NCBITaxon:8128 (checked in OLS). Organism part dermal scale (UBERON:0007380, fish dermal scale; checked in OLS). Template: ms-proteomics + vertebrates (v1.1.0). Factor value[extraction method] = the HGE vs UGE contrast.

Values not available / not applicable:
- modification parameters, precursor/fragment tolerance: not stated in the paper; deposited search .txt could not be read. Modifications set to not available (one column); tolerance columns omitted.
- reduction / alkylation reagent: step stated, reagent not named (kit buffer): not available.
- developmental stage, strain, sex: not stated: not available.
- disease: not applicable (scale-derived gelatin extract).
- dissociation method, collision energy: not stated, columns omitted.

INFERRED: biological replicate 1-3 from the _1/_2/_3 index in the file names (paper says triplicate "unless otherwise specified" but gives no proteomics replicate count; they could be technical injections). Group codes HGE/UGE are defined in the paper (hydro-extraction / ultrasound pretreatment).

Conflicts: PX "No PTMs are included" is a repository dropdown and is not used. PX description ("mechanical evaluation of a biomaterial of gelatin and hydroxyapatite") does not match the paper title; the title/paper were used.

Validation: parse_sdrf (ms-proteomics, vertebrates, --use_ols_cache_only) clean, structural only because the OLS dependencies are not installed here; sdrf_review.py [OK].

## Review status
pending

# PXD022821 SDRF annotation report

## Study
The proteomic response of the coral symbiont Symbiodinium microadriaticum to thermal and nutrient stress (Victoria University of Wellington, Davy lab). Paper: Oakley CA, Newson GI, Peng L, Davy SK. "The Symbiodinium Proteome Response to Thermal and Nutrient Stresses", Plant Cell Physiol 2022, DOI 10.1093/pcp/pcac175, PMC10109209 (PMID 36565060). The Methods state raw data are deposited as PXD022821. The PX record itself still says "publication pending".

## Scope, evidence and decisions
Status: sandbox. 64 rows = 64 deposited raw files (txt.zip, a MaxQuant output bundle, is not a run and was not opened). Deposited vs annotated: 64/64. FTP listing (https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/01/PXD022821/) and PX PROXI file list agree; each raw name is `<date>_<pos>_<CODE><n>[_<timestamp>].raw`.

Label-free DDA, LTQ Orbitrap XL (paper; PX says "LTQ Orbitrap"; raw headers NOT read, no shell network), 300 min gradient, MaxQuant 1.6.3.4: trypsin, carbamidomethyl C fixed, oxidation M and protein N-term acetyl variable (paper Methods, not the deposited parameters.txt). Template: ms-proteomics only (no algal sample template exists; strain not licensed).

STATED: species, three nutrient regimes (low N/low P; imbalanced high N/low P; high N/high P), 25 vs 34 C, each sample analysed twice as technical replicates, per-group proteomic n (Table 1: low 6/7, imbalanced 5/5, high 5/5), trypsin, beta-mercaptoethanol denaturation.

INFERRED (why sandbox):
- Filename code -> condition. The paper never uses the codes. L = low, C = 25 C, T = 34 C are supported by the counts (LC 6 files-samples, LT 7 match Table 1). HL = imbalanced (high N, low P) and HN = high (high N, high P) are inferred from the letters and from n (HL 5/5 fits imbalanced; HN 5 + pooled/6 fits high). The HL/HN assignment could be swapped.
- Number after the code = biological replicate (tube number within regime).
- Technical replicate: when a sample has two raw files (plain name and name with a 12-digit timestamp), plain = 1 and timestamped = 2. Which is truly the first injection is unknown. Samples with one file (HLC3, HLT4, LT4, HNC3and7) get 1.
- 25-1-19_1_HNC3and7.raw is read as one run of HNC3 and HNC7 combined (pooled sample = pooled); biological replicate set to 3. The paper does not mention it.
- HNT has 6 samples (1,3,4,5,6,7) vs 5 in Table 1; one is presumably excluded from the paper's analysis but all are deposited and annotated.

## Values not available / not applicable
- organism part, disease: not applicable (axenic algal culture). cell type: not available (not stated).
- dissociation method, precursor/fragment tolerance, alkylation reagent: not available (paper does not state; deposited search parameters not read).
- reduction reagent: beta-mercaptoethanol (PRIDE:0000610) as the stated denaturant/reducing step; weak evidence.
- strain (e.g. CCMP2467), culture source: not stated in paper, omitted (column not licensed by ms-proteomics).

## Conflicts
PX instrument "LTQ Orbitrap" vs paper "LTQ Orbitrap XL": paper used. Modifications from paper prose, not parameters.txt (PX says "no PTMs").

## Validation
`parse_sdrf validate-sdrf --template ms-proteomics --use_ols_cache_only`: no errors (OLS ontology checks unavailable in this install); sdrf_review.py [OK].

## Review status
Pending.

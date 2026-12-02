# PXD037255 SDRF annotation report

## Study
A gephyrin-like protein links cell division and polar elongation in Corynebacteriales (PX title). Formaldehyde-crosslinked co-IP interactomics of SepF and GLP, plus total proteome, in Corynebacterium glutamicum ATCC 13032. Paper: "Eukaryotic-like gephyrin and cognate membrane receptor coordinate corynebacterial cell division and polar elongation", Nat Microbiol 2023, PMID 37679597, PMCID PMC10522489, DOI 10.1038/s41564-023-01473-0. Its Data availability statement cites PXD037255 (the PX record itself still says "publication pending", so the paper link was verified from the paper side).

## Scope, evidence and decisions
sandbox, 40 rows x 36 columns, template ms-proteomics only (no bacterial organism template exists). Label-free, 1 row per raw file.

Deposited vs annotated: PX record lists 40 raw files (re-derived from PROXI datasetFiles, not a cached count) and 40 rows. Raw files: 8 co-IP groups x R1-R4 = 32 (Cglu-antiSepF, Cglu_SepF_Scarlet-antiSepF, Cglu_Scarlet-antiScarlet, Cglu_SepF_Scarlet-antiScarlet, Cglu_SepFmut_Scarlet-antiScarlet, Cglu-antiGLP, Cglu_DGLP-antiGLP, Cglu_DGLPR-antiGLP) + Cglu_PT_{1..4}_{1,2} = 8. Also deposited, not annotated (not raw): 32+ PatternLab-style search-output .txt files, two fasta files, checksum.txt.

Evidence (stated): strains, antibodies and bait pairs from the abstract and paper Methods (anti-SepF or anti-Scarlet for SepF; anti-GLP for GLP in Cglu, delta-glp control, delta-glpr); 0.25% formaldehyde, 20 min, 30 C; CGXII minimal medium (1% gluconate, 6 h, 30 C for SepF co-IPs); 2 M urea, 10 mM DTT, 55 mM iodoacetamide, trypsin; Q Exactive Plus; DDA top 12, MS1 200-2000 m/z at 70k; PatternLab for Proteomics V search, 35 ppm precursor tolerance, Cys carbamidomethyl fixed, Met oxidation variable, up to 2 missed cleavages. Instrument agrees between paper and PX record.

Evidence (INFERRED): (1) R1-R4 treated as biological replicates (paper states 4 biological replicates for GLP; SepF replicate number not stated). (2) Cglu_PT = total proteome of wild type (paper: total proteome, 3 biological replicates, 1 cm gel slices; 4 PT sets are deposited). The _1/_2 suffix is not explained anywhere I could read; I encoded it as comment[fraction identifier] 1/2 (possible gel slices) with technical replicate 1. It could instead be technical replicates. (3) "SepFmut" = SepF K125E/F131A-mScarlet strain, from the Methods mention of that mutant. (4) The PT growth medium is given as CGXII minimal medium only.

Left not available: dissociation method, collision energy, fragment mass tolerance (not stated in the Methods I could read; HCD on a QE Plus was not assumed), fractionation method (gel-slice nature of PT unconfirmed), treatment for PT rows (crosslinking of total proteome not stated). Not applicable: organism part, cell type, disease, developmental stage (whole bacterial cells), enrichment process for PT rows. Reduction/alkylation reagents are stated (DTT, iodoacetamide) and filled.

Columns strain or breed and growth condition are not licensed by ms-proteomics (they come from vertebrates/plants templates), but the bacterial precedent PXD034530 uses them and the BigBio sdrf_review.py gate prints [OK]. Reviewer may prefer to move them.

Not checked: the PRIDE FTP directory and search-output files could not be opened (cloud browser got connection timeouts three times), so the instrument was not confirmed from raw headers and modifications come from Methods prose, not the deposited PatternLab outputs.

Validation: `parse_sdrf validate-sdrf --use_ols_cache_only` clean (structural only, OLS dependencies absent); `sdrf_review.py` [OK]. NCBITaxon:1718 (Corynebacterium glutamicum) checked live in OLS but the file uses the label only (characteristics are bare labels).

## Review status
pending.

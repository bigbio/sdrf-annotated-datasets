# PXD019439 SDRF annotation report

## Study
Selective TiO2-based enrichment methods for analyzing phosphopeptide content of small-size complex samples (RCNS Budapest, Toth / Drahos). PX record: "publication pending"; PRIDE references list empty, no DOI. No paper was available, so Methods come from the PRIDE sample/data processing protocols only.

## Scope, evidence and decisions
sandbox: 8 rows x 44 cols, templates ms-proteomics + human + cell-lines (v1.1.0), each validated with parse_sdrf (structural only; the ontology plugin is not installed here, so accessions were checked against the cached OLS dumps in ~/.cache/sdrf-pipelines) and sdrf_review.py [OK].

Deposited vs annotated: PROXI record lists 8 Bruker `analysis_*.baf` runs and 8 Byonic `*.mgf_*_Byonic.xlsx` outputs (one per run). All 8 runs annotated, one row each (label free, 1 fraction). `.baf` is the Bruker maXis raw format. The PRIDE FTP listing could not be opened (upstream connect error), so the file list is the PROXI datasetFiles list (saved in scratch/PXD019439/proxi_summary.txt); an unlisted run cannot be excluded.

Sample: HeLa tryptic digest (250 ng) spiked with a 250 fmol peptide/phosphopeptide mix (file names "250ngHeLa250fmolMix"), enriched by different TiO2 protocols. Factor = enrichment method.
- STATED: HeLa (PRIDE sampleAttributes, keywords, file names), protocol list ST-LA, ST-DHB, ST-50CA, ST-1000CA, ST-AA, MON-AA, MON-50CA; Byonic 15 ppm / 35 ppm, K/R C-terminal cleavage, 2 missed cleavages, fixed carbamidomethyl, variable oxidation, pyro-Glu (Q, E), ammonia-loss (N-term C), protein N-term acetyl, phospho STY, deamidation NQ, methyl (N-term, H K N R).
- INFERRED (why this is sandbox): run -> method mapping comes from file-name codes, none is stated as a map: 1MCA3 = ST-1000CA (1 M = 1000 mM citric acid), MON-AA-3 = MON-AA, LA3 = ST-LA, 50CA3 = ST-50CA, DHB3 = ST-DHB, ST-AA3 = ST-AA, MON-CA-3 = MON-50CA. `C18_K3` has no counterpart in the protocol; it is recorded as "C18 clean-up only, no TiO2 enrichment (INFERRED control)" which is a guess.
- INFERRED: trypsin (Byonic cleavage K/R C-terminal; digestion enzyme never named); DDA (shotgun proteomics; acquisition mode not stated); instrument maXis MS:1001541 from the PRIDE structured field only (no raw header read; Bruker .baf is consistent). A sibling file in this campaign uses MS:1001547 "maXis series"; the specific maXis term was kept.
- Biological replicate = 1 and source name = HeLa_<method>: the trailing "3" in every run name is not explained and was not used as a replicate index.

## Values left not available / not applicable
- age, cell type, developmental stage: not stated for the HeLa line (age is required by the human template, so `not available`). Cell line taken as parental HeLa CVCL_0030 (no vendor/clone stated; flag).
- dissociation method, ms1 scan range, collision energy: not stated in the PRIDE text (maXis CID would be a guess).
- reduction / alkylation reagent: not stated; carbamidomethyl is in the Byonic fixed list, so `not available`, not `not applicable`.
- fractionation: none described, fraction identifier 1.
- organism part `uterine cervix` and disease `cervical adenocarcinoma` come from HeLa cell-line identity (PRIDE gives cervix carcinoma DOID:2893, cell culture BTO:0000214); Cellosaurus was not re-checked live.

## Conflicts
PRIDE says disease "cervix carcinoma" and organism part "cell culture"; the SDRF uses cell-line-derived values. PRIDE `quantificationMethods` is empty; label free is assumed from the design.

## Review status
pending

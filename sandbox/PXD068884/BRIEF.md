# PXD068884 SDRF annotation report

## Study
Mechanisms affecting fluoride tolerance in the environmental bacterium Pseudomonas putida (Ets L et al., J Bacteriol 2026;208(4):e0047925, "Adaptive evolution of Pseudomonas putida in the presence of fluoride exposes novel functions of a benzoate transporter"; DOI 10.1128/jb.00479-25, PMID 41920165, PMC13104614, CC BY). The paper's Methods cite PXD068884 (checked in the Europe PMC JATS full text).

## Scope, evidence and decisions
sandbox, 24 rows (24 deposited .raw x 1 label-free channel, no fractionation). Deposited-vs-annotated: PX record lists 24 raw files, mqpar.xml, a P. putida FASTA, peptides.xlsx, proteinGroups.xlsx; all 24 raw files are annotated, nothing excluded.

Design (STATED in paper): label-free LC-MS/MS on LTQ-Orbitrap XL (PX record MS:1000556 and Methods agree), MaxQuant + Perseus, 3 independent cultures per strain, harvested at OD580 about 0.1 (early exponential), strains KT2440 WT, DcrcB, D3125 (PP_3125 deletion) and DcrcB D3125, each grown with and without NaF; NaF doses chosen per strain for similar lag-phase effects: WT 33 mM, DcrcB 0.2 mM, D3125 30 mM, DcrcB D3125 3.5 mM.

File name to sample map (INFERRED from file names, not stated anywhere I could read): WT = KT2440; dcrcB = DcrcB; d3125 = D3125; dd = DcrcB D3125 (double); NaF in the name = NaF-treated; trailing 1-3 = biological replicate; d3125_1..3 are the untreated D3125 runs. Replicate number as file suffix is assumed to be the biological replicate index.

Templates: ms-proteomics only (bacterium, no organism template applies). characteristics[strain or breed] carries the genotype; characteristics[treatment] and factor values strain and treatment.

Values left not available and why: dissociation method, precursor and fragment mass tolerance, reduction and alkylation reagent and modification parameters: sample-prep and search settings are not described in the paper; the deposited mqpar.xml could not be read (PRIDE FTP timed out through the cloud browser, the PRIDE file viewer refused it). Cell type, organism part, disease: not applicable (bacterium).

INFERRED: acquisition = DDA (label-free LTQ-Orbitrap XL, not stated); cleavage agent = Trypsin (not stated in Methods or PX record, assumed standard); material type = cell; NaF concentration per strain taken from a Methods summary (retrieved through a summarising fetch, not verbatim).

Conflicts: PX record says "No PTMs are included"; not used as evidence. Medium for the proteomics cultures is not unambiguous in the Methods (LB vs M9 CAA glucose), so no medium column was written.

Validation: parse_sdrf validate-sdrf --template ms-proteomics --use_ols_cache_only passes (OLS ontology checks unavailable, structural only); sdrf_review.py prints [OK]. NCBITaxon:160488 (Pseudomonas putida KT2440) verified in OLS.

Unblock to annotated: read mqpar.xml (enzyme, fixed/variable mods, tolerances) and get the submitter's file-to-strain key.

## Review status
pending

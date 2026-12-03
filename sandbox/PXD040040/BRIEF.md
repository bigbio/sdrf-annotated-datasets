# PXD040040 SDRF annotation report

## Study
SWATH proteomics analysis of pig liver microsomes (Popescu et al., Toxins 2023, 15(4):299, PMID 37104237, PMC10143337, DOI 10.3390/toxins15040299). The paper cites PXD040040 (Data availability); the PX record lists the publication as pending, but PRIDE v3 references it. Weaned TOPIGS-40 piglets, 30-day diets: C control, A by-product antioxidant meal (5% grape seed + sea buckthorn), M AFB1 62 ppb + OTA 479 ppb, AM both. Liver microsomes, trypsin, label-free SWATH on a TripleTOF 5600+, DIA-NN 1.8.1 library-free.

## Scope, evidence and decisions
sandbox: 48 rows x 37 columns; templates ms-proteomics, vertebrates, dia-acquisition (all v1.1.0), each validated against the whole file.

Deposited vs annotated: PX record lists 48 .wiff + 48 .wiff.scan (sidecars, not separate runs) + DIA-NN outputs (report.tsv, reportLib.tsv, speclib files, report.unique_genes_matrix.tsv, FASTA). Names are {C,A,M,AM}{1-4}_Lm{1-3}.wiff = 4 groups x 4 x 3 = 48. All 48 annotated, none excluded. comment[data file] = the .wiff names.

Stated: group definitions, diets and toxin doses (PRIDE protocol, paper); 4 biological x 3 technical replicates per condition (paper Results); Trypsin Gold; DTT/IAA; DIA-NN carbamidomethyl C + Ox(M); MS1 400-1250, MS2 100-2000, 64 variable windows; instrument TripleTOF 5600+ (protocol text; PRIDE field says TripleTOF 5600, text wins, MS:1002584).
Sex = female and the 4-animals-per-group sampling come from the PMC full text (read through a summarising fetch, not verbatim).

INFERRED: source name = one animal (digit 1-4 after group code) and Lm1-3 = technical injection triplicates. File names are the only link; the paper does not define "Lm". The animal numbers 1-4 are labels, not tied to ear tags (the paper does not map them to the 10 animals per group).
Disease: C and A = normal (INFERRED from design); M and AM = not available (toxin exposure is not a stated disease).

Left not available: cell type, developmental stage (weaned piglet, no verified term), dissociation method, precursor/fragment mass tolerance (DIA-NN auto), scan window limits and isolation window width (64 variable windows, no table deposited; .wiff headers not read).
Ontology checks were done against the local sdrf-pipelines OLS parquet caches (NCBITaxon:9825 Sus scrofa domesticus, UBERON:0002107, MS:1002584, PRIDE:0000450/0000608/0000599, UNIMOD:4/35, PATO:0000461), not live OLS (no network, WebFetch rate limited).

Conflicts: PRIDE instrument TripleTOF 5600 vs text 5600+. PRIDE PTM list (hydroxylated residue, iodoacetamide derivative) matches Ox(M) + carbamidomethyl. Not checked in raw .wiff headers or report.tsv.

Validation: parse_sdrf per template (ontology checks unavailable, structural only): pass. sdrf_review.py gate output checked.

## Review status
pending

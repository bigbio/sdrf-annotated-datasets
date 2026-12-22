# PXD064530 SDRF annotation report

## Study
Cleavage preference of metalloprotease EA1 (PICS-type iTRAQ assay). Broomfield GR, Kleffmann T, Saul DJ, Wilbanks SM. FEBS Lett 2025;599(22):3332-3343, doi 10.1002/1873-3468.70123, PMID 40878811, PMC12643060 (Univ. Otago, Dunedin). The paper describes this MS experiment, but the Europe PMC/PMC text read does not show a PXD064530 statement (Data availability section not read); the link rests on the PX record's DOI and the matching title/abstract.

## Scope, evidence and decisions
Status: sandbox. 4 rows = 1 deposited raw file (23062_EA1Cleavage_iTRAQ.wiff; .wiff.scan companion) x 4 iTRAQ channels. Deposited-vs-annotated: FTP folder holds .msf, .mzML, .pep.xml, .wiff, .wiff.scan, .xlsx; only .wiff is vendor raw, so all runs with a sample are annotated.

Channel map (STATED, Methods): iTRAQ 8plex 113 = buffer-only control, 114 = thermolysin (TLN), 115 = EA1, 116 = EA1 F133L. Sample = E. coli BL21(DE3) lysate, reduced (DTT)/alkylated (IAA), trypsin library (16 h, 37 C), then 16 h at 75 C with each test protease (1:100) or buffer, N-termini labelled with iTRAQ.
Instrument: TripleTOF 5600+ (Eksigent nanoLC 415), DDA, HCD, MS1 m/z 400-1300 (STATED); PX record says TripleTOF 5600 (MS:1000932 used). Search: Proteome Discoverer 2.5 on the mzML, no enzyme, 50 ppm / 0.1 Da, carbamidomethyl static, Oxidation (M), Deamidated (N), iTRAQ8plex (K, Y, peptide N-term) dynamic.

Single organism: Escherichia coli (PX also lists B. thermoproteolyticus and Geobacillus sp. EFT1 for the test proteases, which are reagents, not sample organisms; the sample species is E. coli).
Template: ms-proteomics only (no organism template for bacteria; strain BL21(DE3) is therefore kept in the source name, since characteristics[strain or breed] is not licensed by ms-proteomics/sample-metadata).
Biological replicate = 1 for each channel (no replicates exist; INFERRED convention).

## Values left not available / not applicable
- organism part, cell type, disease: not applicable (bacterial whole-cell lysate).
- fractionation method: not applicable (no fractionation).
- No not-available values.

## Stated vs INFERRED
- STATED: channel map, instrument family, labels, enzymes, tolerances, scan range, reagents.
- INFERRED / unresolved (why sandbox):
  1. Modification parameters come from Methods prose; the deposited .msf (1.3 GB, authoritative) was not read (no network from shell, not range-read).
  2. Methods describe two LC-MS runs (a short pooled test run and the main normalised pool, 130 min gradient); the deposit contains one wiff, assumed to be the main pooled run. Not confirmed from wiff headers.
  3. comment[cleavage agent details] = Trypsin (library preparation); the search used no enzyme and samples were additionally cut by thermolysin/EA1, which is the experimental variable (carried in treatment/factor value).
  4. Instrument 5600+ recorded as TripleTOF 5600 (no separate 5600+ term checked).
- Ontology accessions: PRIDE ITRAQ113-116 (PRIDE:0000531-34) verified live in OLS; other accessions (UNIMOD 4/35/7/730, MS:1000932/1001251/1000422, PRIDE:0000627/608/599) reused from earlier campaign files or the PX record, not re-queried (parse_sdrf ontology validation unavailable here).

## Validation
parse_sdrf validate-sdrf --template ms-proteomics: clean (structural only, OLS deps not installed). sdrf_review.py: [OK].

## Review status
pending

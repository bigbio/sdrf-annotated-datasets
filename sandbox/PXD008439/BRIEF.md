# PXD008439 SDRF annotation report

## Study
Changes in the proteome of Mediterranean sea urchin Paracentrotus lividus due to activation of its immune system (PLoS One 2020;15(2):e0228893, doi 10.1371/journal.pone.0228893, PMID 32074628, PMC7030939). The paper states "PXD008439" in its data deposition statement, so the PX-linked paper is the right one.

## Scope, evidence and decisions
sandbox 8 rows x 34 cols (ms-proteomics + invertebrates, both v1.1.0). Label-free DDA, Bruker maXis II ETD Q-TOF (PRIDE/paper), no fractionation (fraction 1).

Deposited vs annotated: 24 files = 8 mzXML (PRIDE category RAW), 8 mzid, 8 mgf (281474976712594-601). Annotated all 8 mzXML runs; mzid/mgf are search outputs/peak lists derived from them. No vendor raw (.d/.baf) was deposited, so comment[data file] holds the mzXML names (PRIDE-classified RAW); CI advisory "peak_list_data_file" fires for this reason.

Design (paper, STATED): 40 adult animals, eight groups of five; LPS (E. coli, 2 ug/mL coelomic fluid) or artificial coelomic fluid control; coelomocytes at 1, 3, 6, 24 h; the 5 animals of a group pooled (1e7 cells), 25  ug digested. One pool per condition, no biological replicates (authors say so) -> biological replicate 1, pooled sample = pooled, one source name per group.
File to group map is from file names (Control_1h_2, LPS_1h, Control_3h, LPS_3hUJRA, Control_6h, LPS_6h, Control_24h, LPS_24h): INFERRED from names, consistent with the 8 groups of Fig 1. Suffixes "_2" and "UJRA" are unexplained.

Technical values: Mascot/MaxQuant per PRIDE protocol: trypsin (paper: Lys-C + trypsin, both annotated), carbamidomethyl fixed, oxidation M and deamidation N,Q variable, 7 ppm / 0.05 Da, MS range 150-2200 (paper). Instrument term MS:1001547 "Bruker Daltonics maXis series" (no maXis II term in MS).
Ontology checked live in OLS: NCBITaxon:7656, CL:0000421 coelomocyte, UBERON:0036217 coelomic fluid, MS:1001547. Lys-C, Trypsin, UNIMOD 4/35/7 and PRIDE DDA reused from prior files in this campaign (not re-queried).

Left not available/not applicable: strain/breed (wild-caught, unstated) = not available; dissociation method (unstated) and reduction/alkylation reagents (paper says reduced and alkylated, reagent not stated; PRIDE PTM tag hints iodoacetamide but not used) = not available; disease = not applicable (healthy animals, LPS challenge is the treatment). Sex not stated; column omitted.
Factors: treatment (LPS vs control), time (1/3/6/24 h).

Conflicts: PRIDE says Mascot search against S. purpuratus; no conflict with paper. validate: parse_sdrf OK for both templates (ontology check skipped, deps missing); sdrf_review.py [OK] with advisory peak_list_data_file.

## Review status
pending

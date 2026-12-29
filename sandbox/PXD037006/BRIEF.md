# PXD037006 SDRF annotation report

## Study
Mouse osteoclast secretory lysosomes nLC-ESI-MS/MS (Pavlos lab, UWA). Paper linked by PRIDE: Ng PY et al., Nat Commun 2023, "Sugar transporter Slc37a2 regulates bone metabolism in mice via a tubular lysosomal network in osteoclasts", PMID 36810735, PMC9945426, DOI 10.1038/s41467-023-36484-2. Its Data availability statement cites PXD037006 (checked in the Europe PMC XML). Sibling PXDs PXD037813 and PXD037910 are not part of this file.

## Scope, evidence and decisions
sandbox: 60 rows x 34 columns, templates ms-proteomics + vertebrates (v1.1.0). Label-free, one row per raw file.

Deposited vs annotated: PROXI lists 60 .raw files = 2 sample types (whole-cell "Homogenate", SPION-enriched secretory lysosomes "SLyso") x 3 BioRep x 10 gel fractions (1-10); all 60 annotated. Also deposited but not annotated (not raw): one .msf (2019-10-31 name) and one .mgf peak list.

Stated (paper Methods + PRIDE protocol): WT Slc37a2+/+ mouse BMM-derived osteoclasts (RANKL 10 ng/ml, M-CSF); 10 ug of homogenate or SL fraction F2 per biological triplicate, 1D NuPAGE gel, lane cut into 10 fractions, in-gel trypsin digestion (Shevchenko); Orbitrap Fusion, Top Speed DDA, MS1 120k 375-1500, HCD 35%, ion trap MS2; Proteome Discoverer 2.3, UniProt mouse, trypsin, 2 missed cleavages, 4.4 ppm precursor tolerance.

Mapping: source name = <Homogenate|SLyso>_BioRep<n>_WT; biological replicate = n; fraction identifier = gel slice number from file name; technical replicate 1; assay name = source + _Fraction<k>.

Values left not available (stated nowhere I could read): developmental stage, strain, sex (paper gives only "WT mice"), fragment mass tolerance, reduction and alkylation reagent. Not applicable: enrichment process for whole-cell homogenate.

## INFERRED / open points (why not "annotated")
- Modifications: the deposited .msf (PD 2.3) could not be range-read from this environment, so the search settings were NOT read from the deposit. Carbamidomethyl C fixed and Acetyl protein N-term variable come only from PRIDE's PTM list (acetylated residue, iodoacetamide derivatized residue); the N-term position and variable/fixed status are inferred. Oxidation M was not added because nothing states it. Reviewers should read the .msf Workflows table.
- Reduction/alkylation reagent left "not available" although IAA is implied by the PRIDE PTM string.
- enrichment process = "Enrichment" (PRIDE:0000585) for SLyso is a coarse term; I did not find a specific EFO child of EFO:0009090 for SPION lysosome isolation. It is also the factor value.
- fractionation method SDS PAGE = PRIDE:0000568 (label verified in OLS; its being a child of PRIDE:0000550 not checked).
- organism part "bone marrow" (UBERON:0002371) and cell type "osteoclast" (CL:0000092) verified in OLS; cells are in vitro osteoclasts derived from bone marrow monocytes, so organism part is a derivation choice. disease = normal (WT mice; inferred).
- Whether SLyso BioRep n and Homogenate BioRep n come from the same culture is not stated; they are treated as independent sources sharing only the replicate number.
- Homogenate cells were presumably also SPION-pulsed (osteoclasts were pulsed, then homogenized); not stated, so no treatment column.
- Validation: parse_sdrf reported ontology validation unavailable (structural only); sdrf_review.py prints [OK]. Accessions above were checked by hand in OLS via the cloud browser, not by the validator.

## Review status
pending

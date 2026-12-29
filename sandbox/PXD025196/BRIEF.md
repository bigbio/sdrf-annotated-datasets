# PXD025196 SDRF annotation report

## Study
Embryonic developmental arrest in the annual killifish Austrolebias charrua: a proteomic approach to diapause III (Chalar et al., PLoS One 2021;16(6):e0251820; PMID 34086690, PMCID PMC8177498, DOI 10.1371/journal.pone.0251820). The paper states "PXD025196" in its data availability, so the PX link is correct (PX record itself lists the paper as pending).

## Scope, evidence and decisions
Status: sandbox. 18 rows x 33 columns, templates ms-proteomics v1.1.0 + vertebrates v1.1.0.

Deposited vs annotated: PRIDE FTP (2021/05/PXD025196) holds 18 raw files (DIA_n_{A,B,C}.raw, PRE_n_{A,B,C}.raw, n=1..3) plus 6 PatternLab search outputs (DIA_1..3.txt, PRE_1..3.txt) and README.txt, which maps each search txt to its three raw files. All 18 raws annotated; 1 row per raw (label free).

Design (STATED): 3 biological replicates per stage; stage 41 early prehatching embryos (n=20,20,20 embryos pooled per replicate) vs stage 43 = diapause III (n=17,20,8). Each SDS-PAGE lane was cut into 3 gel fragments processed independently (= A,B,C, annotated as fraction 1,2,3; fractionation method SDS PAGE). Pre-fractionation lane = one sample, so source name = PRE_n / DIA_n.

Key trap: "DIA" in file names means diapause (stage 43), NOT data-independent acquisition. Acquisition is DDA (paper, PX record).

Technical (STATED in PX sample/data protocols and paper): LTQ Velos (MS:1000855), CID, NCE 35, MS1 400-1200, top-10 DDA, trypsin, DTT/IAA in-gel, Comet (PatternLab v4.0): carbamidomethyl C fixed, oxidation M variable, precursor tolerance 800 ppm. Species A. charrua; NCBITaxon currently names it Garcialebias charrua (NCBITaxon:3738819), used as the label (PX record uses genus Austrolebias, taxid 308056).

Values left reserved:
- fragment mass tolerance: not available (not stated; search txt files not parsed).
- strain or breed, sex: not available (wild-caught adults from La Coronilla, Rocha used for breeding; embryo sex not stated).
- cell type: not applicable (whole embryos).
- disease: normal (healthy embryos; diapause is a developmental state, carried by factor value).

Verified live in OLS: NCBITaxon:3738819, UBERON:0000922 (embryo), MS:1000855, PRIDE:0000568 (SDS PAGE). Other accessions (MS:1000133, MS:1001251, PRIDE:0000627/0000608/0000599, UNIMOD:4/35) reused from prior campaign files.

Stated vs INFERRED:
- INFERRED: PRE_n/DIA_n numbering equals the paper's replicate order 1-3 (file names and paper order agree but no explicit table); A/B/C = the three gel fragments of the lane (README groups them per search file; gel-fragment order not stated).
- INFERRED: developmental stage free text ("stage 41 embryo, early prehatching" / "stage 43 embryo, diapause III") from the paper's stage definitions; no EFO term used.
- Modifications taken from PX data-processing protocol and paper, not from deposited search parameters (PatternLab txt not opened).

Conflicts: PRIDE instrument field says generic "LTQ"; protocol text and paper say LTQ Velos (used). PX "No PTMs" contradicts the search (Ox, CAM) (search used). PX organism genus-level Austrolebias vs species A. charrua (species used).

Validation: parse_sdrf validate-sdrf passes for ms-proteomics and vertebrates (structural only; OLS dependencies not installed locally); sdrf_review.py prints [OK].

## Review status
pending.

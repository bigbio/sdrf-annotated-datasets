# PXD001307 SDRF annotation report

## Study
Protein profiling of the oil palm leaves samples (Elaeis guineensis, University of Nottingham Malaysia). Tan HS et al., "Proteomic profiling of mature leaves from oil palm (Elaeis guineensis Jacq.)", Electrophoresis 2017;38(8):1147-1153, PMID 28198080, DOI 10.1002/elps.201600506. The abstract (Europe PMC) cites PXD001307. The paper is closed access and not in PMC: only the abstract was read, not the Methods.

## Scope, evidence and decisions
Status: sandbox. 34 rows x 26 columns, templates ms-proteomics + plants (v1.1.0), one row per deposited spot file (label free).

- Deposited vs annotated: PRIDE FTP lists 34 `SpectrumNN<code>.mzXML` files (typed RAW in README.txt), 34 .mgf and 34 .mzid.gz, plus generated mzTab/mgf. All 34 are annotated. Spot numbers run 1-9 and 11-35; spot 10 is absent. The abstract says 35 spots were identified, so the deposit holds one fewer than the abstract states. The file list is from the FTP index and README.txt, not cached counts.
- Each mzXML is one MALDI-TOF/TOF spectrum set from one 2DE gel spot. Source name is `oil_palm_leaf_gel_spot_N` and the factor value is `spot N`, as in the PXD002397-maldi precedent. Which gel or plant each spot came from is not stated anywhere I could read.
- Organism Elaeis guineensis (NCBITaxon:51953, verified in OLS; PRIDE says "var. tenera", same taxon). Organ part leaf (PO:0025034 / BTO:0000713, verified).
- Instrument: ultraflex (MS:1000201, verified in OLS), taken from the PRIDE record. No raw-file header exists to confirm the exact model.
- Acquisition DDA (PRIDE:0000627); this is the MALDI MS/MS convention, as in the precedent.
- Modifications: Carbamidomethyl (C, fixed) and Oxidation (M, variable) come from the PRIDE `modifications` field only. I did not open the mzid search files.

## Not available / not applicable
- Developmental stage: not available. The abstract says "mature leaves", which describes the organ and not a stated plant stage.
- Strain or breed, dissociation method, precursor and fragment tolerances: not available (Methods not read).
- Disease: not applicable (healthy leaf tissue, no disease studied).
- Biological replicate: 1 on all rows, a placeholder required by the template. The true replicate structure is unknown.

## Stated vs INFERRED
- Stated: organism, leaf, 2DE, MALDI-TOF/TOF, 34 files, instrument (PRIDE), modification list (PRIDE).
- INFERRED: Trypsin (MS:1001251) as cleavage agent. It is required by the template and no accessible source states the enzyme; in-gel tryptic digestion is the standard for this workflow. This is the main open point.
- INFERRED: biological replicate = 1, and one source per spot.

## Conflicts
- PRIDE lists 35 spots in the abstract versus 34 deposited files. The deposited files are used.
- `comment[data file]` holds .mzXML because no vendor raw file is deposited. The review gate prints [OK] with an advisory (34 peak_list_data_file). The mzXML is the only primary-data type PRIDE labels RAW here, but it is a converted peak-list-type format, which the repo rule normally excludes.

## Validation
`parse_sdrf validate-sdrf --use_ols_cache_only` passes for ms-proteomics and for plants. OLS validation was not available in the validator, so accessions were checked by hand in OLS. `sdrf_review.py` prints [OK] with the advisory above.

## Review status
pending

# PXD033192 SDRF annotation report

## Study
Proteomic analysis of pigmented and amelanotic melanoma cells (Militaru IV, Rus AA, Munteanu CVA, Manica G, Petrescu SM. "New panel of biomarkers to discriminate between amelanotic and melanotic metastatic melanoma", Front Oncol 2022;12:1061832; PMID 36776379, PMCID PMC9909407, DOI 10.3389/fonc.2022.1061832). The PX record links this paper (PubMed 36776379); the Europe PMC abstract does not cite PXD033192, and I did not locate the accession in the Methods text, so the paper-to-dataset link rests on the PX record only.

## Scope, evidence and decisions
Status: sandbox. 81 rows = 81 deposited .raw files (label-free, 1 file = 1 row). Deposited-vs-annotated reconciliation: PX record `datasetFiles` and the PRIDE FTP `checksum.txt` both list 81 .raw and 30 search-output .msf files; the two raw lists are identical (diffed, 0 differences). All 81 raw runs are annotated; none excluded. The .msf files are search results, not data runs, so they are not rows.

Design (from the paper plus file names): HEK293T, A-375, SK-MEL-28, MNT-1 each in normoxia (20% O2) and hypoxia (1% O2, 24 h); SK-MEL-23 and LAU-Me290 normoxia only. Cell-line types and N/H meaning are STATED in the paper (hypoxia chamber 1% O2/5% CO2 24 h; "N" = normoxia, "H" = hypoxia is INFERRED from file names matching these conditions and from the six lines having H runs only for the four lines the paper hypoxia-treated). Run names follow `<date>_<NN><cell line>_<N|H>_run<k>`.
- NN (01/02/03) = biological replicate: INFERRED from the names plus the paper's "three biological replicates for each condition". Each (line, condition, NN) has one .msf, which supports it.
- run<k> = technical replicate: INFERRED (paper mentions "technical replicates" with exclusion lists). Some groups have fewer than 3 deposited runs; only deposited runs are annotated.
- Typo `190731_02SKEML28_H_run01.raw` is mapped to SK-MEL-28 (file name kept verbatim in `comment[data file]`).

Templates: ms-proteomics, human, cell-lines (all v1.1.0), declared on every row. Each validated with `parse_sdrf validate-sdrf --use_ols_cache_only` (all pass; note the local install has no OLS ontology validation, so accessions were checked by hand in OLS/Cellosaurus). `sdrf_review.py` prints [OK].

Cell lines (Cellosaurus accessions verified live): HEK293T CVCL_0063, A-375 CVCL_0132, SK-MEL-28 CVCL_0526, SK-MEL-23 CVCL_6027, MNT-1 CVCL_5624, LAU-Me290 CVCL_S598. The paper says HEK293T; file names say HEK293 (paper wins). Paper: lines are from the European Collection of Animal Cell Cultures, Me290 is a gift (Ludwig Institute Lausanne).

Technical: Easy-nLC II, LTQ-Orbitrap Velos Pro (paper; PX record says LTQ Orbitrap Velos; OLS term used is "Orbitrap Velos Pro", MS:1003096; raw headers NOT read, so instrument remains paper-sourced), 240 min gradient, 60,000 resolution, top 15, fragments detected in linear trap, DDA. Reduction DTT 10 mM, alkylation IAA 55 mM, Lys-C then trypsin. Culture: DMEM (HEK293T, A-375 10% FBS; MNT-1 20% FBS) and RPMI 1640 (SK-MEL-28, SK-MEL-23, Me290; 10% FBS), NCIT terms C185409 / C178973 verified; FBS % not representable.
Search settings (paper, MaxQuant/Andromeda): Trypsin/P, 2 missed cleavages, Cys carbamidomethyl fixed, Met oxidation and protein N-terminal acetylation variable, 20 ppm first search / 4.5 ppm main (annotated 4.5 ppm), fragment 0.5 Da.

## Values left not available / not applicable and why
- organism part = not applicable (cell lines; same convention as PXD046383); cell type = not available (paper does not state it for these lines).
- age: donor ages from Cellosaurus (A-375 54Y, SK-MEL-28 51Y, SK-MEL-23 67Y), not from the paper; not available for HEK293T, MNT-1, LAU-Me290 (no age in Cellosaurus). sex: from Cellosaurus (HEK293T F, A-375 F, SK-MEL-23 F, LAU-Me290 F, SK-MEL-28 M); MNT-1 not available.
- dissociation method, collision energy, fractionation method = not available (not stated; no fractionation described, fraction identifier 1 on every row).
- Disease: melanoma (MONDO:0005105 verified) for the five melanoma lines; HEK293T = "normal" (judgement call, see below).

## Conflicts / caveats (why sandbox)
1. Deposited search output is Proteome Discoverer .msf (30 files, size not checked), while the paper says MaxQuant. Modifications and tolerances are taken from the paper; the .msf were NOT read (no network in shell, cannot range-read SQLite from the browser). The .msf could change the modification list, tolerances and enzyme.
2. Instrument: paper Velos Pro vs PX Velos; raw headers not read.
3. Biological/technical replicate meaning is inferred from file names (see above).
4. Age/sex from Cellosaurus rather than paper.
5. HEK293T disease = "normal" is a convention, not a stated fact (cell-lines template forbids both reserved words in disease).
6. treatment/factor values written as "normoxia (20% O2)" and "hypoxia (1% O2, 24 h)"; the paper states cells were kept in 20% O2 normally and 1% O2 for 24 h.

## Review status
pending.

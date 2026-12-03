# PXD016532 SDRF annotation report

## Study
Analysis of EYA3 phosphorylation by Src kinase (Ionescu et al., Int J Mol Sci 2019;20(24):6307; PMID 31847183, PMC6940942, DOI 10.3390/ijms20246307). The paper's Data Availability lists PXD016518, PXD016520, PXD016526, PXD016532 and PXD016596 without saying which experiment each covers (Europe PMC also tags the PXD mention), so the link to this accession is by that list only.

## Scope, evidence and decisions
sandbox: 24 rows x 39 cols (24 RAW x 1 label-free), templates ms-proteomics + human + cell-lines (v1.1.0). Validates with parse_sdrf (each template separately and combined) and sdrf_review.py prints [OK].

Deposited vs annotated: 24 .raw and 24 .msf (search outputs) in the ProteomeXchange record (PRIDE FTP file list re-derived from the PROXI datasetFiles; raw list in scratch). All 24 raw files annotated, none excluded. Files: 12 named 161217_* and 12 named 290118_*/300118_*, i.e. 6 EYA3 conditions x 2 runs in each group.

Sample: HEK293T (CVCL_0063, Cellosaurus: female, fetus, fetal kidney; verified live) transiently transfected with myc-EYA3 WT, phosphatase-dead D309N, or D309N Y77F, each alone or co-transfected 1:1 with pSLX-c-Src Y527F; anti-Myc IP, SDS-PAGE, in-gel chymotrypsin (stated), TiO2 phosphopeptide enrichment, EASY-nLC II, LTQ-Orbitrap Velos Pro, top 5 CID+ETD, Proteome Discoverer 1.4 / Sequest HT, 10 ppm / 0.6 Da, fixed carbamidomethyl C, variable phospho STY and oxidation M. Chymotrypsin MS:1001306, Orbitrap Velos Pro MS:1003096, CID MS:1000133, ETD MS:1000598, DMEM NCIT:C185409 (label written bare) checked in OLS.

Factor values: EYA3 construct (WT / D309N / D309N Y77F) and c-Src Y527F co-expression (with / without Src), from file names and Methods.

## Stated vs INFERRED
- STATED: cell line, constructs, Src co-expression, enzyme, instrument family, fragmentation, tolerances, search modifications, "two independent experiments, two technical replicates for every sample" (Table 1 caption).
- INFERRED (why this is sandbox): the file-name to experiment map. I assigned the 161217_* files to independent experiment 1 and the 290118/300118 files to experiment 2 (biological replicate 1 / 2), and _run01/_run02 to technical replicate 1/2. The paper gives no dates or run names; the date prefix as the replicate marker is my reading. Also inferred: file-name tokens "Src" = with c-Src Y527F, "EYA3WT" = WT (290118_EYA3WT_HEK293T are the no-Src WT of experiment 2).
- Sex/developmental stage are Cellosaurus attributes of the line (female, fetal stage), not paper statements.

## Values left not available / not applicable
- cell type, disease, age: not available (paper gives no cell type/disease for the line; Cellosaurus age not stated).
- reduction / alkylation reagent: not available. In-gel protocol states neither; the search declares fixed carbamidomethyl (and PRIDE lists iodoacetamide MOD:00397), so the step is not "not applicable". DTT 2 mM / IAA 5 mM appear only in the in-solution protocol of the same paper.
- collision energy, ETD reagent: not stated, columns omitted. characteristics[enrichment process] omitted: no OLS term found for TiO2 phosphopeptide enrichment (only an IMAC term). Fractionation: gel band, none; fraction identifier 1.
- Two dissociation columns (CID and ETD) because both were used per precursor.

## Conflicts
- Instrument: PRIDE/PX record says LTQ Orbitrap Velos; paper Methods (4.6.2) say LTQ-Orbitrap Velos Pro. I used Orbitrap Velos Pro (paper over PRIDE). The raw file headers and the deposited .msf files were NOT inspected (no network from the shell), so this is not confirmed against raw data. The same paper uses an Orbitrap Elite for the in-solution part, which is a different dataset.
- Search modifications come from paper Methods, not the deposited .msf (not opened); a reviewer should check the .msf Workflows node if desired.
- A 2020 PX revision changelog updated the publication; the linked paper does cite this PXD in its list, so no wrong-paper issue.

## Review status
Review status: pending (not yet reviewed).

# PXD023975 SDRF annotation report

## Study
Proteome remodeling in the Mycobacterium tuberculosis PknG knockout: molecular evidence for the role of this kinase in cell envelope biogenesis and hypoxia response (Lima A et al., J Proteomics 2021;244:104276, doi 10.1016/j.jprot.2021.104276, PMID 34044169; not in PMC, read via the OA bioRxiv preprint 10.1101/2021.03.16.435434, which names PXD023975 as the discovery deposit; PRM data are the separate PXD023956). The PX record links this paper.

## Scope, evidence and decisions
Status: sandbox. 60 rows (60 RAW x 1 label-free channel), 32 columns, template ms-proteomics v1.1.0 only (bacterium: no organism template applies). Validates with parse_sdrf (structural only; OLS dependencies not installed here) and sdrf_review.py [OK].

Deposited vs annotated: PX record (ProteomeCentral PROXI full record, 2026-12-02) lists 60 .raw files (6 runs x 10 letters A-J: 150610_WT1, 150612_WT2, 150702_WT3, 150908_KO1, 160303_KO2, 150615_KO3) plus 6 search outputs (WT1-3.txt, KO1-3.txt, not annotated, not raw). All 60 raw files annotated, none excluded. The PRIDE FTP listing timed out, so the list is the PX record's only; names are copied exactly. Raw headers could not be read (no network).

Sample design (stated): H37Rv wild type (WT) vs pknG deletion mutant, three biological replicates each (WT1-3, KO1-3 from file names); grown in 7H9 (Tween 80, albumin-dextrose, asparagine) to early log phase, then 5 days in minimal medium with 10 mM asparagine; bead-beating lysis; 20 ug per sample, DTT 10 mM 56 C, IAA 55 mM; 4-12% SDS-PAGE lane cut into ten slices; trypsin; EASY-nLC 1000 + LTQ Velos, DDA top 10, MS 300-1800, NCE 35; PatternLab/Comet search, precursor tolerance 800 ppm, Cys carbamidomethyl fixed, Met oxidation and Ser/Thr/Tyr phosphorylation variable. Factor value: genotype (wild type / pknG deletion).

Source name encodes strain and genotype because no declared template licenses strain or genotype columns (ms-proteomics only); organism NCBITaxon 83332 verified in OLS ("Mycobacterium tuberculosis H37Rv"). The culture history is recorded in characteristics[treatment] (it is a growth condition, closest licensed column).

Values not available / not applicable: organism part, cell type, disease = not applicable (cultured bacteria; no tissue or host disease); fragment mass tolerance = not available (not stated in the sources read); instrument fine variant unverified.

Stated vs INFERRED:
- INFERRED: fraction letters A-J = the ten gel slices, fraction identifier 1-10 in alphabetical order (the paper says ten slices; the letter-to-slice mapping and order are not stated).
- INFERRED: dissociation CID (LTQ Velos ion trap, NCE 35, activation Q 0.25); the word CID is not in the text read.
- INFERRED: file-name replicate numbers WT1-3/KO1-3 = biological replicates 1-3 (consistent with triplicate extracts).
- Phospho S/T/Y variable is read from the paper, not from the deposited Comet/PatternLab output (not inspected); PX field says "No PTMs", which contradicts the paper; the paper was preferred over the PX field.

Conflicts: PX instrument "LTQ" vs paper "LTQ Velos nano-ESI" (used LTQ Velos MS:1000855); paper abstract 5.7% vs PX description 6.5% changed proteins (irrelevant to SDRF). PRM runs on a Q Exactive Plus belong to PXD023956, not this deposit.

Paper text was read only through a summarising fetch (Methods not reproduced verbatim), so numeric details should be re-checked against the full text.

## Review status
pending

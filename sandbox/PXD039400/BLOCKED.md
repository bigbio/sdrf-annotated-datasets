# PXD039400: not ready for datasets/

**Why it is held:** second review FAIL: conflict filed under wrong rule category in manifest (values supported); one repair pass used

The text below is the annotating agent's report from before review.

# PXD039400 - READY (REVIEW_PENDING_EXTERNAL)
12 rows x 37 cols, ms-proteomics 2.0.0. T. gondii RH AP2XII-1/AP2XI-2 mAID double KD in HFF; IAA 24/32/48 h vs mock (UT runs), 3 biological replicates each (PRIDE protocol + Methods); Q Exactive HF DDA, HCD NCE 30 (raw headers).
Validation: parse_sdrf (online + cache-only), structure, rules, reconcile pass.
Open items: UT harvest time unknown; scan window omitted (ambiguous headers); Mascot results.mzid not opened; host is primary HFF, no cell line column; Trypsin/P (PRIDE) vs Trypsin (paper).
Repair pass (external review FAIL): chromatography duration now the observed span from the MS run headers of all 12 raw files (22799.8-22800.1 s); sampling time "N hour"; factor values split into treatment and sampling time (mock time not available); paper DOI corrected to 10.1038/s41586-023-06821-y; added host organism and dose (500 uM, Methods); strain or breed; reagent label. Supplementary tables unavailable (HTTP 500/503). Awaiting re-review.

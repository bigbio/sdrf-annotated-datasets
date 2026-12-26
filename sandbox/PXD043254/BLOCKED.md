# PXD043254 - blocked (no run-to-sample map)

UHRF1/DNMT1 auxin-degron study in HCT116 (Yamaguchi et al., Nat Commun 2024, DOI 10.1038/s41467-024-47314-4, PMC10997609;
preprint 10.1101/2023.07.11.548318). 98 DIA Thermo RAW files named `20220204_EXPL2_EnUg_SA_KY-1..96` (plus two
"after_maintenance" reinjections). The paper describes chromatome and whole-cell proteome in triplicate over cell lines and
auxin time points, but no source states which run is which.

Exhausted: PRIDE record; combined_Fp_Ch pg/stats matrices (column names are the raw paths only); full text; Supplementary
Information PDF; both Source Data workbooks (no proteomics quantities with run names); raw headers of KY-1 and KY-50 (generic
sample metadata only). No code or data repository holding a sample sheet is linked. Assigning conditions from run numbers or
abundances would be guesswork.

To unblock: the authors' run list (KY number -> cell line, auxin day, chromatome/proteome, replicate).

Noted for a later annotation: raw header instrument is Orbitrap Exploris 480 (PRIDE says Q Exactive HF), HCD NCE 27,
30 DIA windows, 361-1033 m/z; Trypsin + Lys-C; Carbamidomethyl fixed.

# PXD045789: not ready for datasets/

The text below is the annotating agent's report.

# PXD045789: BLOCKED (no SDRF built)

Vibrio natriegens ATCC 14048 proteome under nutrient limitation. Paper: Zhu et al., PNAS 2025, PMC12067254, doi:10.1073/pnas.2427091122.

## Established
- Six timsTOF Pro runs WD039LQ_V1..V6 map to SI Appendix Table S3, batch C (project WD039LQ): V1 LB3; V2 0.4% glucose + 0.4% casamino acids; V3 0.4% glucose; V4 0.4% glycerol; V5 0.4% fructose; V6 50 mM acetate; all 37 C. Deposited MaxQuant parameters (txt_WD039LQ_postsale.zip) match those six files.

## Blocker
- Four further raw files (AD068LQ_V_14 and V_15, each at FS -45v and -65v) belong to a separate MaxQuant analysis (combined.zip; experiments V_14 and V_15, fractions 1 and 2).
- No source gives the growth condition of V_14 or V_15, or says whether they are different conditions or replicate cultures. They are absent from Table S3 and Datasets S1-S3, and the PRIDE protocol describes only the timsTOF workflow.
- Sources tried: PRIDE record and file list, paper full text, SI Appendix, Datasets S1-S3, both search-result archives, and the first 4 MB of one AD068 raw header.

## To unblock
The submitters or authors need to state the conditions and culture design of V_14 and V_15. The six WD039LQ runs could then be annotated, with the AD068 analysis as its own SDRF file.

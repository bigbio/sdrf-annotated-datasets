# PXD007151: blocked

Reason: no-sample-map. The 162 MALDI-TOF/TOF runs are single 2D-gel spots, and no public source says whether each spot was excised from the K. pneumoniae-infected gel or the E. coli OP50 control gel, so the factor value cannot be assigned. The source replicate gel is also unknown (replicates-unknown).

Unblock: the submitter provides, per run file, the source gel (infected or control), time point and biological replicate (or states the pooling).

## Checked
- PRIDE record: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD007151
- PRIDE file list (162 .run and 162 Mascot .xml, paired by name): https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD007151/files/all
- Paper Methods, Results and Figure 1: https://doi.org/10.3389/fcimb.2017.00393
- Supplementary Tables 1-3 (spot number, protein, scores; no direction of regulation): https://pmc-oa-opendata.s3.amazonaws.com/PMC5592217.1/Table1.PDF , https://pmc-oa-opendata.s3.amazonaws.com/PMC5592217.1/Table2.PDF , https://pmc-oa-opendata.s3.amazonaws.com/PMC5592217.1/Table3.PDF
- Search output header (example): https://ftp.pride.ebi.ac.uk/pride/data/archive/2017/09/PXD007151/G11_24h_279.xml

## Known facts for a later annotation
- Caenorhabditis elegans Bristol N2, L4 stage, whole organism; 12, 24 and 36 h exposure.
- Trypsin; carbamidomethyl (C) fixed, oxidation (M) variable; 1.2 Da; 1 missed cleavage (Mascot PMF export).
- G11_24h_279.xml has the search title G11_12h_279 (time point disagreement to resolve with the submitter).

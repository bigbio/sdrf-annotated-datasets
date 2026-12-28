# PXD032726 - BLOCKED

Reason: no-sample-map, replicates-unknown (supplementary tables inaccessible). The four runs (20190311_SMondal_Khavari_9739_Exid251_S9 to S12.raw) cannot be assigned to YY1-motif bait or control, and replicates are not established.

Unblock: Supplementary Tables 28 and 29 of doi:10.1038/s41592-022-01552-w (Europe PMC PMC10202087, NIHMS1881961-supplement-Supplementary_Table_PROBER.xlsx) opened in a browser, or a run-to-sample and replicate table from the submitters. Table 28 may only give results columns; check that they can be tied to the raw file names.

## Checked
- PRIDE record and file list (4 raw, 4 mzid.gz, 4 mgf): no sample sheet or descriptive names.
- Paper text (author manuscript): PXD032726 is PROBER-MS with on-bead processing (Extended Data Fig. 10f-g); no file mapping.
- Zenodo 6600968 analysis code: no on-bead data and no Exid251 names.
- Raw headers (first 1.5 MB of each): no sample name; vials 1:B,3 to 1:B,6 (not evidence of identity).
- File lists of PXD023732 and PXD029470: no Exid251 files.
- Supplement: Europe PMC (not open access), PMC link (browser interstitial), publisher (HTTP 503).

## Established, for whoever completes it
- Homo sapiens, HEK293T, YY1-motif PROBER, on-bead streptavidin processing, trypsin, label free.
- Instrument per raw headers: Orbitrap Elite (PRIDE record says Q Exactive HF, which is contradicted). MS1 Orbitrap, MS2 ion-trap CID 35 NCE, top 15, 120 min.
- Alkylation with acrylamide (propionamide on Cys).
- The PRIDE data protocol (Byonic v1.4, 10 ppm, 0.4 Da) and the paper (Byonic v4.1.5, 12 ppm) differ; check the mzid search parameters.

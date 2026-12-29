# PXD056889: Identification of Polycystin-1 interacting proteins

Reason: no-sample-map. No public source says which of the 62 deposited runs belongs to which of the six samples, and the PRIDE method description contradicts the deposited files.

Unblock: The submitter provides a run-to-sample table (.D folder, sample, gel slice), explains the sample codes P and W and the runs at position P1-A-02, and corrects the instrument, protocol and search settings.

## What was checked

- PRIDE project record and file list: PC1.zip and PC1_Search.xml only. No publication is linked, and a Europe PMC query for the accession returned nothing.
- PC1.zip (central directory and selected members read by HTTP range): one folder, #570_574, with 62 Bruker .D runs (series 0292 and 0293, 31 each).
- RUN.LOG of all 62 runs: acquired 26-27 April and 4-5 May 2012. 8 runs are at autosampler position P1-A-02. The other 54 are at distinct plate-and-date positions. Positions do not name a sample.
- PC1_Search.xml: Scaffold 5.3.3 export of Mascot and X!Tandem results against SwissProt (2011). Sample names are P1, P2, P3, W1, W2 and W3. There are no spectrum or run identifiers.
- Instrument: the method folders are EsquireControl (Bruker ion trap) with an Agilent 1200 Chip Cube. PRIDE states LTQ Orbitrap XL / Elite, a self-packed column and MaxQuant.
- Design: PRIDE states PC1-transfected HEK 293T cells against untransfected controls, three biological replicates, 8-12 gel slices per lane. Which code is which condition is not stated.

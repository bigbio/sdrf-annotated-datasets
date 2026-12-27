# PXD055168: BLOCKED (no SDRF built)

## Reason
1. Replicate relationship not established. The six runs are named DMSO/TMZ repeat1-3. No accessible source says whether
   they are independent pulldowns (biological replicates), repeated preparations of one lysate, or re-injections. So the
   number of samples (source names) cannot be set. Run suffixes do not establish this.
2. The cell material is not identified. PRIDE says only "GBM cells". The paper's abstract mentions patient-derived
   xenograft and organoid models, and names no cell line for the pulldown.

## What would unblock it
The Methods, figure legend and supplement of Liao et al., Sci Transl Med 2024, doi:10.1126/scitranslmed.ado1573
(PMID 39356744), or an author statement, giving:
- the cell line or cell model used for the LINC01956 RNA pulldown;
- whether repeat1-3 are independent experiments;
- which RNA bait and control the pulldown used (sense/antisense, or LINC01956 only under DMSO and TMZ), with the TMZ
  dose and exposure time.

## Sources tried
- PRIDE record and file list: read.
- Europe PMC: abstract only, no PMC ID, no open full text, no supplementary files, no data links.
- Unpaywall: closed access, no repository copy. Crossref: no related preprint listed.
- Publisher article page (science.org): HTTP 403. Not worked around; the supplement was therefore not obtained.
- figshare and BioStudies search, GEO search for LINC01956 and the PubMed-to-GEO link: no record of this study's supplement.
- 20240824.mzid.gz and the headers of the six deposited mzML files: no cell line or replicate statement.

## Established (reusable)
- Organism: Homo sapiens. Study: LINC01956 RNA pulldown, DMSO versus TMZ (from file names; TMZ context from the abstract).
- 6 raw files, one per condition and repeat number: LXY-{DMSO,TMZ}-repeat{1,2,3}.raw.
- Instrument: Q Exactive (MS:1001911), PRIDE record and mzML headers. DDA, label free, no fractionation described.
- Acquisition start (mzML headers): DMSO 1 and 2 on 2023-07-23; DMSO 3 and TMZ 1 on 2024-01-07; TMZ 2 and 3 on
  2024-02-25. Condition is partly confounded with acquisition date. The dates do not settle the replicate question.
- Trypsin, up to 2 missed cleavages, precursor tolerance 10 ppm (PRIDE protocol and mzIdentML agree).
- PRIDE protocol: HCD, collision energy 28, 120 min gradient.

## Conflicts to resolve before building
- Search software: PRIDE says PEAKS Online 11; the deposited mzIdentML is from PeptideShaker 3.0.8 (SearchGUI output).
- Fragment tolerance: PRIDE says 0.05 Da; the mzIdentML says 10 ppm.
- Modifications: PRIDE lists fixed carbamidomethyl (C) and variable protein N-terminal acetyl, deamidation (N, Q) and
  oxidation (M); the mzIdentML lists none.

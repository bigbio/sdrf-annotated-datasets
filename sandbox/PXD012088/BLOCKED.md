# PXD012088: BLOCKED

Verdict: BLOCKED (sample identity of 6 of 64 raw runs cannot be established; paper full text and supplement are not available).

## Dataset
Comparative analysis of high molecular mass subproteomes of eight Bothrops snake venoms
(PMID 30825662, DOI 10.1016/j.cbd.2019.01.012). Shotgun MS (Q-Tof Ultima in-gel digests, LTQ Orbitrap Velos
in-solution digests). Hosted on PRIDE only. 9 raw archives (zip), 64 raw runs inside them.

## Why blocked
1. Six runs are not described anywhere in the evidence I could read, so their sample and fraction cannot be written
   without inventing it:
   - `OB_ERIC_BP2_20160520_20.raw`, `OB_ERIC_BP3_20160520_21.raw`, `OB_ERIC_BP4_20160520_22.raw`, `OB_ERIC_BP5_20160520_23.raw`
     (in the B. leucurus archive; Velos, 40 min "BSA_top5_35min" method).
   - `OB_ERIC_BM_100kDa_20160520_25.raw` and `Q_EG_Bmoojeni_100kDa_20160516_07.raw` (in the B. moojeni archive).
   The PRIDE protocol describes the Velos only for a 90 min, top-10 in-solution method of a single SEC peak-1
   fraction per species. The 40 min top-5 method in these raw headers does not match it, and "100kDa" is not a
   fraction or band named in the protocol. "BP2-5" being gel bands 2-5 of B. pradoi (a leucurus synonym used in
   one pkl file name) is a guess from file names only.
2. Publication full text is not open (Europe PMC: abstract only, no PMCID, no supplementaryFiles). Publisher
   supplement guesses (ars.els-cdn.com mmc1/mmc2) returned 404. Supplementary Table S1 (band to protein / re-run
   on Orbitrap) is the document that would settle the band-to-run map and the Velos re-runs.
3. The PRIDE file list holds 9 zip archives, not runs, so the run list had to be read from the zip directories.
   The zips were read through HTTP range requests, plus the instrument header of each run.
4. Smaller points an annotator must settle: `Q_EG_Bmoojeni2_BAND4_20160404_17.raw` carries the header sample
   description `EG_Bc2_4` (cotiara-style) although name, sequence number (14-17) and archive say B. moojeni;
   `Q_EG_Bleucurus_BAND1` has header `EG_Bp_1` and its pkl is named Bpradoi; neuwiedi bands 1-2 and insularis band 7
   have no raw file (only pkl for some), which is fine but means fraction numbers are not contiguous.

## Evidence checked
- PRIDE record and protocols (`evidence/pride.json`), file list, zip directory listings.
- Run headers (Q-Tof `_HEADER.TXT`, `_INLET.INF`, `_extern.inf`; Thermo raw header strings) for all runs: Q-Tof
  Ultima 30 min gradient (3 to 50 percent B at 15 min, 1 uL/min trap method), Velos 90 min top-10 CID method for the
  eight in-solution runs.
- pkl peak-list files (band numbers agree with raw names; the two neuwiedi BAND2 pkl files are identical).
- Europe PMC record, Crossref record. No Bothrops study with this PMID or title exists in `datasets/` or `sandbox/`.
- Siblings PXD012095 and PXD012097 are RNA-modification (epitranscriptomics) datasets with different titles and
  no publication; they are not duplicates of this study.

## What would unblock it
- Supplementary Table S1 and the Methods of the paper (or the authors) to state what OB_ERIC_BP2-5, OB_ERIC_BM_100kDa
  and Q_EG_Bmoojeni_100kDa are (species, band or fraction, protocol).
- Then annotate as one SDRF (ms-proteomics + vertebrates, source = pooled venom per species, `comment[fraction
  identifier]` = band number, instrument per run from the raw header, trypsin, carbamidomethyl fixed, oxidation
  variable, Q-Tof 0.6 Da / 0.6 Da and Velos 10 ppm / 0.6 Da), or annotate the 58 established runs as a sandbox file
  and add the rest later.

## Partial file
`PXD012088.run_map.partial.tsv`: run to species / material / instrument for all 64 runs, with the six unresolved ones
marked NOT ESTABLISHED. No SDRF, manifest or provenance record was written.

# PXD062475 - BLOCKED (TMTpro channel-to-sample map not established)

## Reason
The deposit is a TMTpro-multiplexed proteome of 12 EL4 mouse cell samples: control, Chic2 KO,
Stub1 KO and Chic2 delta-IFRPD, in triplicate, pooled into one plex. No public source that could be
read states which TMTpro channel carries which sample. An SDRF needs one row per channel and file,
so writing it would require inventing the channel map.

## Established from public evidence
- Design: 4 groups x 3 replicates = 12 samples, one pooled TMTpro plex (PRIDE sample protocol).
- Files: 16 raw files, eb11991-eb12002 (F1-F12) and eb12036-eb12039 (F13-F16), each with an mzIdentML.
  The protocol describes 24 consolidated fractions; only F1-F16 are deposited (submission type PARTIAL).
- Organism: Mus musculus. Cell line: EL4.
- Instrument: Orbitrap Eclipse (protocol; raw headers of F1 and F16). The PRIDE project field says
  Orbitrap Fusion Lumos, which conflicts with both.
- Method name in the F1 and F16 raw headers: 120min_FAIMS_3CV_lrMS2_turbo_ThermoRTS_mouse_TMTpro_agc250.
  It indicates FAIMS with three CVs, which the PXD062475 protocol does not mention.
- Acquisition: DDA, CID MS2 in the ion trap, real-time-search-triggered SPS/MS3 quantification (protocol).
- Digestion: Lys-C then trypsin. Fixed: TMTpro (+304.2071, K and peptide N-term), carbamidomethyl C.
  Variable: oxidation M. Precursor 50 ppm, fragment 1.0005 Da (protocol; the F1 mzIdentML shows the
  same modification masses).

## Evidence checked for the channel map
- PRIDE project record and complete file list: no design, annotation or channel file.
- F1 mzIdentML: searched for channel and sample labels in the software, spectra-data and related
  elements; none found. Spectra data points to an mzXML named after the fraction.
- F1 and F16 raw file headers (first 3 MB): pool identifier "tc-1252" and method name; no channel
  labels found.
- Article text (PMC12483072 author manuscript): states groups and n = 3, no channel assignment.
  Mass spectrometry methods are deferred to Supplementary Note 1.
- Supplementary files (Note 1, Tables 1-7): NOT READ. Europe PMC supplementaryFiles refuses the article
  as not open access; the PMC file links return a reCAPTCHA challenge; the publisher links return
  HTTP 503. The PMC open-data bucket holds only the article text and XML. The challenge was not bypassed.
- figshare search by article DOI: no result. Crossref: no preprint relation found.
- Linked PXD049402 is the same study's CD8+ T cell ubiquitinome/proteome experiment with different
  samples; its channel layout says nothing about this plex.
- sdrf-tools fetch and channel-evidence failed on Europe PMC HTTP 500 errors; the record was gathered
  directly from the PRIDE and PMC endpoints.

Reporter intensities were not used to guess which channel is which knockout.

## What would unblock it
1. The TMTpro channel-to-sample table for pool tc-1252 (from the submitter or the proteomics core), or
2. Supplementary Note 1 or Supplementary Table 6 of doi:10.1038/s41590-025-02231-6, downloaded by a
   person, if either names the TMT channel of each sample. Column headers with group names alone,
   without channel labels, would not be enough.

It is also worth asking the submitter whether fractions 17-24 exist.

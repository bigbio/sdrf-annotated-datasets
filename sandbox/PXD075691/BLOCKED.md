# PXD075691 - blocked

Reason: the biological sample behind each LC-MS/MS run cannot be established. Each run is one spot cut from a 2D gel; no public source says from which treatment (control, drought, high temperature, combined) or biological replicate gel the spot was cut.
Reason: no vendor raw files are deposited (only MGF peak lists, Mascot DAT, XML and mzIdentML).
Unblock: the submitter provides, per run or spot number, the gel(s) the spot was excised from (treatment and biological replicate, or a statement that spots from several gels were pooled) and deposits the Thermo raw files.
Unblock: the submitter confirms the instrument.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD075691 (153 files: 39 MGF, 39 DAT, 39 XML, 36 mzIdentML).
- Paper (PMID 41901459, PMC13030461): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13030461/fullTextXML. Methods say selected spots were overlaid onto gel images and excised; they do not say from which gel.
- Supplement plants-15-00939-s001.zip: not read; the Europe PMC and publisher requests returned HTML pages, not the archive. The text read cites Supplementary Figure S1 as plant photographs.
- Search outputs for all runs, under https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD075691/.

## What is established
- Run to spot number: each peak list name embedded in the search output carries the spot number; the 39 numbers are exactly the spots of paper Tables 1 (abundance, 21) and 2 (carbonylation, 18). See run_spot_map.tsv.
- Organism Solanum tuberosum, cultivar Lech, leaf (PRIDE record and paper).

## Disagreements to settle
- Instrument: paper says Orbitrap Exploris 480, PRIDE says Orbitrap Fusion.
- Precursor tolerance: paper says 5 ppm; searches of the 15 runs F131301-F131316 used 20 ppm (fragment 0.1 Da, 1 missed cleavage; the paper says 0.01 Da and 2), and F129690 and F129705 used 6.41 and 20 ppm (F129705 fragment 0.035192 Da). All searches: Trypsin, Carbamidomethyl (C) fixed, Oxidation (M) variable.
- Replicates: the paper states three biological replicates per treatment (pools of six leaves) in one section, four for the 2D-gel work, and six in another section.

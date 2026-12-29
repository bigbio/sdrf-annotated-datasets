# PXD001793 - BLOCKED

**Project:** Proteome response in maize to methyl jasmonate (Zea mays L. Dongnong 250, leaf, 2-DE spot identification, ESI-MS/MS)
**Publications:** PMID 25885025 (PMC4375847), PMID 26509185 (PMC4579290)
**Reason:** no source states whether each run's spot was cut from a methyl jasmonate (225 uM, 12 h) gel or a control gel, so the treatment (the factor of the study) cannot be assigned to any run.
**Unblock:** the submitters provide a table with data file, spot number, source gel (methyl jasmonate or control) and biological replicate.

## The gel of origin

Each file is numbered after one protein spot (1-62). The sources do not agree on where the spots came from:

- PMC4375847, results: "Protein spots from both control and MeJA group were excised and identified." Figure 4 legend: "Protein spots from both MeJA treatment (A) and control group (B) were identified." No spot is assigned to either group.
- Figure 4 of PMC4375847 and Figure 1 of PMC4579290 draw the numbered circles only on the methyl jasmonate gel (A); the control gel (B) has none. A numbered position on a gel image does not state which gel was cut.
- Supplementary tables S1 and S2 give identities, fold changes and up/down/new status, not the gel that was cut. Taking "new" spots as treated and "down" spots as control would be inference.
- The PRIDE XML result files read (58 of 60 by sample name, 2 more on a second pass) give one sample name for all: "MeJA-responsive proteins".

Three biological replicates per group are described, but no source says which replicate gel a spot was cut from.

## Other points to resolve

- Data files: 14 of the 62 deposited .XML (mzML) files are about 7 kB (sizes in the PRIDE file list; spot 23, 26, 28, 29, 30, 31, 33, 35, 36, 37, 38, 39, 41, 42). 23.XML, which was opened, holds no spectrum although its spectrumList states a count of 3404.
- Instrument: the paper and the PRIDE XML say QSTAR XL; the mzML headers of 16 files say 4000 Q TRAP (spot 23, 24, 28, 29, 30, 31, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44).
- Source files: several mzML files name the same .wiff (for example 8.XML and 9.XML name 8.wiff; 47.XML to 51.XML name 47.wiff). Whether their spectra differ was not checked.
- Search settings: the paper gives 0.2 Da for precursor and fragment and carbamidomethyl (C) as variable; 38.dat and 47.dat give 1 Da, 0.6 Da and carbamidomethyl (C) as a fixed modification.

## What was checked

- PRIDE record and file list (https://www.ebi.ac.uk/pride/archive/projects/PXD001793; https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD001793/files/all): 62 .XML (RAW), 60 PRIDE XML, 2 Mascot .dat, 60 MGF and 60 mzTab files
- mzML headers of all 62 .XML files (first 20 kB), 23.XML in full, the PRIDE XML metadata, 38.dat and 47.dat
- Full text of both papers, supplementary tables S1 and S2 of PMC4375847 and the gel figures (https://europepmc.org/article/PMC/PMC4375847, https://europepmc.org/article/PMC/PMC4579290)
- Supplementary files from https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4375847/supplementaryFiles. The publisher's static links answered 503 and were not needed once Europe PMC served the files.

No SDRF was written.

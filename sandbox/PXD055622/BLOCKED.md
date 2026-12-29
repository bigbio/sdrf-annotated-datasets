Reason: The deposit holds no per-sample data files. It has three ZIP bundles (Patients.zip, RhoA_dilution.zip, Statistics_two_surfaces.zip), each with many MALDI-TOF spot acquisitions from different samples or conditions. comment[data file] can name only deposited files, so all 20 patients would share Patients.zip with the same label, and the sample-to-file mapping cannot be expressed.
Unblock: The submitter deposits one file or archive per spot acquisition (Bruker acquisition folder), with a sheet stating the patient, toxin concentration or control, chip and replicate for each. Alternatively the specification allows a data file to be a path inside an archive.

Checked:
- PRIDE project record and file list (3 ZIP files and STATISTICS_RhoA_latest.xlsx).
- ZIP central directories, listed by HTTP range requests (no spectra downloaded).
  - Patients.zip has folders "Sample 1 1" to "Sample 20 2", which look like patient number and duplicate. This reading comes from the folder names and the duplicate design in the paper.
  - RhoA_dilution.zip uses "concentration A" to "F" and buffer controls. No checked source states which concentration each letter is.
- Workbook: sheet names and text cells. It labels concentration B as 25x diluted and C as 125x diluted.
- Full text of the paper (PMC12054005). Supplementary figure files were not downloaded.
- Scope note: the assay measures glucosylation of one recombinant RhoA substrate on a chip after incubation with stool. It is intact-protein MALDI-TOF, not proteome profiling.
- The community repository has no datasets/ or sandbox/ entry for this accession in the local checkout. Open pull requests and claims were not checked.

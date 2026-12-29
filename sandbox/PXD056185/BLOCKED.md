# PXD056185: BLOCKED

## Reason
The deposited raw files do not belong to the study that the record describes. The record and its publication
(PMID 39665174, doi:10.1021/acs.jproteome.4c00444) describe peribacteroid-space vesicles from four
rhizobium-legume pairs (Sinorhizobium fredii HH103 with soybean and Lotus burttii; Rhizobium tropici CIAT 899
with common bean and L. burttii), three biological replicates each. The deposited search results cover all 27
deposited .d runs and show a Pseudomonas aeruginosa PA14 study (archive names mention LemA1 and LemA2).
No organism, sample, condition or replicate can be assigned to any run without inventing it, so no SDRF was built.

## What was checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD056185
  (27 .d.7z runs and two PEAKS result archives).
- Result archives, both downloaded from
  https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD056185/ :
  - 20220408_Viktoria_AllSamples_LemA1-LemA2.7z: PEAKS Studio 10.6, database UP_PA14_2019-05-03. Its PSM table
    names all 27 deposited runs (3,571 to 24,747 PSM rows per run). All 2,537 protein rows are P. aeruginosa PA14.
  - 20220408_Viktoria_4-6_LemA2.7z: a 12-run subset, database UP_PA14, all 1,775 protein rows PA14.
- Publication full text (Europe PMC, PMC11705226) and its supplementary files (Tables S1-S8, Figures PDF):
  the protein tables are rhizobium and legume searches with columns for 6 or 9 samples. They give no run names,
  and nothing maps them to the 27 deposited runs.
- A related bioRxiv preprint on P. aeruginosa LemA1/LemA2 (doi:10.64898/2026.10.21.759321), with overlapping
  authors. Only the abstract was read (bioRxiv API); the full-text request was rate limited (HTTP 429) and was
  not retried. That these runs belong to the preprint is an inference, not established.

## Observations that do not establish a design
- Run labels are J, K, L (each acquired twice), 1-6 (each acquired twice), Viktoria 2, 4, 6, and A-F. No source
  says what they stand for.
- The lemA-like protein PA14_56810 has 334 to 509 spectra in runs T4037, T4039 and T4041 and at most 31 in any
  other run.

## What would unblock it
- The submitters replacing the raw files with the symbiosome vesicle runs, or correcting the record to the
  P. aeruginosa study; and
- in either case a run-to-sample table (strain, construct or host, fraction type, biological and technical
  replicate) for every deposited run.

## Side note for the submitters
The PRIDE organism field lists "Lobelia burttii subsp. burttii"; the publication studies Lotus burttii.

# PXD079388 - BLOCKED (no acquisition files deposited)

## Established
- Targeted (PRM) study of BRD9 degrader WA-68. PRIDE lists PXD079388 as SRM/MRM, submission type PARTIAL. Publication: DOI 10.1158/0008-5472.CAN-25-5405, PMID 42361322, PMC13575562.
- The deposit holds 11 files: three Skyline documents (BRD9_tc_6h/24h/48h .sky, .skyd, .sky.view), BRD9_paper_Fig2DE.csv and BRD9_sample_annotation_figS2A.pdf. It holds no .raw, mzML or other acquisition file. PRIDE's RAW category label is on the Skyline files.
- The Skyline documents name 37 distinct Thermo .raw files (6 h: 15; 24 h: 13; 48 h: 9 new, plus 6 DMSO runs shared with the other documents). The Fig2DE table names 6 further runs (PXP0961_ONC_1A-2C). None of these 43 runs is in the deposit.
- The sample map for the 37 time-course runs is available in BRD9_sample_annotation_figS2A.pdf (run, treatment, concentration, time). The Fig2DE table gives treatment and replicate letter for its 6 runs; the paper's Figure 2D legend states MV-4-11 cells, 100 nmol/L WA-68 or DMSO, 6 h.
- The companion PXD079670 (BioID, TMT, DDA) lists 3 files (a .pdResult, a PSM table and an annotation PDF); none is a PRM acquisition file.

## Points for whoever resumes
- PRIDE lists Q Exactive HF; the Skyline documents record model "Q Exactive". Check the raw headers.
- PRIDE says tryptic digestion; the Skyline peptide settings name enzyme "LysC-GluC" (cut DEK).
- PRIDE disease is "acute leukemia" while the paper title concerns synovial sarcoma. The cell line of the time-course runs was not established here.
- The Skyline documents list variable carbamidomethyl (C), a second cysteine modification "Preomics_NHS" (C6H11NO), and heavy C-terminal K/R labels (spiked-in standards).

Reason: comment[data file] has to name acquisition files in the deposit, and none of the acquisition files was deposited; the Skyline documents and chromatogram caches are processed results covering many runs each.

Unblock: the submitter adds the 37 time-course .raw files and the 6 Figure 2D/E .raw files to PXD079388 (or names the public accession that holds them).

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD079388
- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD079388/files/all
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/06/PXD079388/BRD9_sample_annotation_figS2A.pdf
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13575562/fullTextXML
- https://www.ebi.ac.uk/pride/archive/projects/PXD079670

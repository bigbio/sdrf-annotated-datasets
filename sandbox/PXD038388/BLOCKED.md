# PXD038388 - BLOCKED (not MS proteomics: suspension mass cytometry)

## Established
- The study is CyTOF mass cytometry of bone marrow cells with metal-tagged antibody panels (Waldenstrom macroglobulinemia patients and healthy donors). It has no protein digestion, LC-MS/MS acquisition or peptide search, which SDRF-Proteomics templates describe.
- The deposit has 143 files: 142 .fcs files (71 B panel, 71 TME panel) and analysing_tools.docx, a short description of the cytometry data analysis. There are no mass spectra.
- The PRIDE record labels the experiment type "mass spectrometry imaging"; the sample processing protocol describes suspension-cell acquisition on a CyTOF 2, not imaging.
- The header of one inspected file (pBM-WM-81_B_panel.fcs) is FCS 3.0, instrument cytof2, exported by Cytobank from a concatenated, normalized file.
- File names carry a donor or patient code and a panel, so the block is not due to a missing file-to-sample map.
- Only the abstract of the linked publication (PMID 36533670, DOI 10.1002/ijc.34405) was read; the Europe PMC full-text request failed with HTTP 500.

Reason: not MS-based proteomics (antibody-based mass cytometry); no SDRF was built.

Unblock: none expected; exclude from SDRF-Proteomics annotation unless the specification adds a mass cytometry template.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD038388
- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD038388
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/12/PXD038388/
- https://pubmed.ncbi.nlm.nih.gov/36533670/

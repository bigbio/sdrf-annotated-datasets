
BLOCKED. No SDRF built: the antibody used for each run is not stated per file.

- Study: MAP-IT spatial interactomics method (PMID 43155076, PMC13848821, open access). Multi-tissue: tonsil, cell-type experiments, and anti-EGFR vs isotype on CRC tumour and adjacent colon from 7 patients (168 runs), plus a liver metastasis. Deposit: 462 timsTOF .d runs and DIA search matrices.
- CRC runs named <code>_tumor_01..12 / <code>_adj_13..24 (MD007, MD008, SF008, SF013); MD009, SF057 and SF060 carry no tissue label. SF017 runs appear in the colon search matrix but not in the MassIVE raw listing used here.
- Methods say targeted-antibody conditions used odd sections and isotype controls even sections. Nothing states that the number in a file name is the section number, so using it would be assigning the condition from file numbering.
- Checked: full text, supplementary PDF (Table 3 gives patient characteristics), search matrix headers, params.xml, PROXI record.
- Would unblock: the authors' run sheet (file, patient, tissue, antibody). If they confirm file index = section number, the labelled patients can be annotated directly.

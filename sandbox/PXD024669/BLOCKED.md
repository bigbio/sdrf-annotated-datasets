# PXD024669 - BLOCKED (draft SDRF, not reviewed, do not use)

Reason: all 176 spectra are MS1-only MALDI-TOF profiles of intact serum proteins, and the required column comment[proteomics data acquisition method] has no truthful value (it must be a descendant of PRIDE:0000659 and allows no reserved word; DDA would be false).

Unblock: a PRIDE term for MS1-only acquisition, or a curator exception (curator). Then replace the placeholder root term, re-validate and run the independent review.

## What was checked

- PRIDE record, deposited position table, Mascot files, all four FID archives (acqus headers), abstract of doi:10.1002/rcm.9121. The full text is closed access.
- Draft: 176 rows (42 patients x 2 spots in p_DSS and p_FFS; 2 patients x 2 spots in DSS and FFS). Every data file path exists in its archive and its target position matches the table.
- parse_sdrf passes only with warnings (cache-only ontology check of the root term); this does not make the root term allowed.

## Other points for a later round

- Disease, age and sex are not available per patient.
- FFS.FID acquisition comments read "Filterpapier" (filter paper), DSS.FID comments "Klinischer Filter"; the submitter should confirm the preparation of these 8 spectra.
- DSS.FID and FFS.FID (2015, flexControl 2.4) were not acquired with the same setup as the 2018 files; they carry the instrument family term only.

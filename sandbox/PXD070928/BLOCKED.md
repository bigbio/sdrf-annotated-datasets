# PXD070928 — BLOCKED

`PXD070928` is held in `sandbox/PXD070928/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: no run→sample/group map for the 72 SWATH runs (`SWA01_01`–`SWA36_02`, 36 opaque sample IDs × duplicate injections) or 12 DDA library runs (`DDA07`–`DDA37`); PRIDE description defines MSC-CM/BMAd-CM from 3 bone marrow donors and MM.1S/OPM2/RPMI-8226 cell pellets alone or with CM, but no source assigns any sample/condition/replicate to a file number. Raw `.wiff` headers carry only file stem as Sample Name (Sample ID empty), both PeakView `.swath` sessions list only wiff filenames, no sample sheet/design/search parameter file was deposited, and PRIDE has `references: []` with PX XML publication pending (`MS:1002858`); Europe PMC/PubMed/Crossref/OpenAlex/bioRxiv searches found no publication or preprint (only unrelated related-lab papers; 2023 PMC9874147 is a different PXD032753 study). Required `characteristics[organism part]` also differs by sample class (bone marrow-derived MSCs/BMAds vs blood for MM.1S/OPM2/RPMI-8226 per Cellosaurus) and cannot be assigned per run; `not available` is a `sdrf-tools rules` blocker. Mixed DDA/DIA deposition (dia-acquisition template cannot cover both) and instrument conflict (PRIDE TripleTOF 6600+ vs raw header TripleTOF 6600) recorded for future annotation. No SDRF/provenance produced; report at `annotations/PXD070928.report.md`.

## Files

- `sandbox/PXD070928/BLOCKED.md` — this note
- No SDRF was built (see reason above).

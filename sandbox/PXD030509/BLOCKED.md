# PXD030509 — BLOCKED

`PXD030509` is held in `sandbox/PXD030509/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: label-free DIA-PASEF time-course of MDA-MB-231 and MCF-10A cells treated with 10 µM 3D-NAF-144-67 for 0/1/3/6 h, but **no run → (cell line, time point, replicate) map** exists. 43 raw `.d.zip` files (`PTC-DIA-S1_279`…`PTC-DIA-S42_320` plus the 0.5-µL reinjection `PTC-DIA-S1-halfuL_321`; 42 distinct sample IDs) carry only `SampleID = PTC-DIA-S#`, empty `Description`, sequential vial positions `Slot2:10`–`51`; `analysis.tdf` `SampleName` is the run ID and `Description` empty. Paper (Sohn et al., Chem Sci 2022, PMC9200128, full text read) gives the two cell lines, four time points and DIA-PASEF/Spectronaut methods but no sample table or replicate count (42 is not divisible by 8). Supplement is the 8-page ESI PDF only (Table S1 lipids, Figures S1–S11; no proteomics sample table); Europe PMC supplementary/BioStudies/PMC OA S3 confirm no other file; RSC page 403/404; Data Availability cites only PRIDE; Zenodo/figshare/GitHub searches empty. Spectronaut `.sne` header/settings/library (bounded range reads) name runs only by file name and show a single condition/library `Ron_human_timecourse_06022021`; no per-run condition map. Also PRIDE `sampleProcessingProtocol` is from an unrelated mouse-heart dataset (`heart tissues (left ventricle)`, 6 animals Control/CISD2-KO/Old, 25 µg trypsin DDA) and contradicts the paper/repository cell-line record. `characteristics[cell line]` is required with no reserved word under `cell-lines`, and disease/timepoint/factor values are per-run unknown; assigning them would fabricate. Unblock with the authors' run/sample sheet (`Linda-Ron_High-pH for timecourse_05242021` / prep sheet) mapping S1–S42 to cell line, time point and replicate, or a re-deposition with descriptive sample metadata. No SDRF/provenance/validation produced; report at `annotations/PXD030509.report.md`.

## Files

- `sandbox/PXD030509/BLOCKED.md` — this note
- No SDRF was built (see reason above).

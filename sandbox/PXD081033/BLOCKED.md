# PXD081033 — BLOCKED

`PXD081033` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD081033)) is held in `sandbox/PXD081033/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

The public evidence does not establish whether the six runs are independent biological samples. The deposited search tables label six columns Vehicle-1..3 and LPP-H-1..3, but the raw files carry only two sample IDs (H25547648a, H25547649a), each with three sub-runs (aP1, bP1, cP1). No publication, sample protocol or data protocol says whether these are three animals per group or three aliquots, preparations or injections of one (possibly pooled) specimen per group. Within-group variability does not settle it (median CV, protein level: Vehicle 9.9%, LPP-H 8.7%; precursor level: 15.5%, 13.9%). Under SDRF v2.0.0 section 9.2, writing six biological units, or six distinct unresolved source names, could fabricate the biological sample size.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/api/proxi/v0.1/datasets/PXD081033
- http://www.iprox.org/page/project.html?id=IPX0018364000 (static page; fields are filled by script and were not readable)
- https://www.omicsdi.org/dataset/iprox/PXD081033 (sample_protocol and data_protocol are empty)
- http://download.iprox.org/IPX0018364000/IPX0018364001/Proteins_Summary.xlsx
- http://download.iprox.org/IPX0018364000/IPX0018364001/Peptides_Summary.xlsx
- Raw-file headers of all six deposited .raw files
- sdrf-probe literature search by accession and by title keywords: no matching publication among the results inspected
- Web search by title, peptide and submitting group: only the repository record mirrored on OmicsDI

## Files

- `sandbox/PXD081033/BLOCKED.md` — this note
- No SDRF was built (see reason above).

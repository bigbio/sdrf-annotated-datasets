# PXD071233 — BLOCKED

`PXD071233` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD071233)) is held in `sandbox/PXD071233/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

The treatment arm of each run cannot be verified. The deposit describes two arms (intraperitoneal dithizone vs control solution, IEC-EVs purified 6 h later) and holds two label-free runs (21P06200001.raw, 21P06200002.raw), but no public source says which run is dithizone and which is control. The search output uses only the codes b1_1 and b2_1, the raw sequence rows record only vial positions RB1 and RB2, and no publication or preprint was found (ProteomeXchange lists it as pending). Assigning the arms from file order or from protein abundances would be a guess, and an SDRF without the assignment could not encode the study's only contrast.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD071233 (XML record: description, file list, publication pending)
- iProX project IPX0014403000 and subproject IPX0014403001 pages, their JSON endpoints and XML files (no experimental or informatics protocol, no sample table)
- http://download.iprox.org/IPX0014403000/IPX0014403001/proteinGroups.txt (only search file deposited)
- Raw files 21P06200001.raw and 21P06200002.raw: first 4 MB and last 8 MB of each (headers, sequence row, instrument method)
- Europe PMC searches, including preprints, by accession, iProX identifier, submitter name and topic
- Two web searches by topic, submitter and institution

## Files

- `sandbox/PXD071233/BLOCKED.md` — this note
- No SDRF was built (see reason above).

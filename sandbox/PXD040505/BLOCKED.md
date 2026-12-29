# PXD040505 blocked

Reason: no-sample-map. 12 of the 18 deposited raw files cannot be assigned to a condition: Seq65317-65320 (4), Seq72621 and Seq72623-72626 HF (5), and Seq72621, 72625, 72626 List_HF (3).
Unblock: the submitter provides a run-to-sample table (material, treatment or shRNA, culture duration, biological replicate) for Seq65317-65320 and Seq72621-72626.

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD040505
- Paper and supplements (Melamed et al., Cell Reports 2023, doi:10.1016/j.celrep.2023.112473, PMC10323212).
- MaxQuant outputs 65768txt.zip and 66171txt.zip: Seq61547, Seq61548 and Seq65768 are FN_1, FN+LoxL3_1 and FN_2; Seq66171 is Control_1 (LOXL2 experiment). The other runs named in these outputs (65769-65771, 66172-66176) are not deposited.
- Table S3: Seq72622_List_HF.raw is HASMC ECM, shControl, 8 days.
- PD results (.msf) for Seq65317-65320: searched against a mouse database, mouse fibronectin identified, mouse LOXL3 among the top proteins in 65319 and 65320 only. This does not state the treatment, so none was assigned.
- Raw file headers: acquisition method, instrument and vial position only.

## Limitations of the draft SDRF

- 18 rows; unknown values are written as "not available". It does not pass validation: biological replicate is unknown for most runs.
- `sdrf-tools rules` reports organism-part blockers for the in vitro fibronectin runs and the mouse runs.
- Source names carry the facility sample ID. No source states that the HF and List_HF runs of one ID are the same sample, so each run has its own source name and no technical replication is asserted.
- HF search settings were read from Seq72626_HF-2.msf only and applied to all HF and List_HF rows; check them against each result file.
- The human fibronectin runs, the mouse runs and the HASMC runs are separate analyses and should become separate SDRF files once unblocked.

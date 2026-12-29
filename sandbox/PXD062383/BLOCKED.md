# PXD062383: BLOCKED

## Reason
1. Replicate structure cannot be established. Each condition (compound x temperature) has files numbered 1-3; no source says whether these are independent preparations or repeat injections. The SDRF omits both replicate columns, and its one-source-per-run naming is provisional.
2. The deposit record does not match the files. PRIDE and the submitter's dissertation describe an Orbitrap Fusion Lumos experiment with six temperatures and 5 uM BVIX. The files are Waters ion mobility (high-definition MS) data at 47, 50 and 53 C, and the acquisition folder name says 10uM. No search parameters or raw files are deposited.
3. Two peak lists appear truncated: Ctrl_53C_3 and b-BV_47C_1_redo.

## Evidence checked
PRIDE record and file list; byte ranges of the 18 MGF files and 4 mznld files; Europe PMC searches; mBio 2024 (PMC10936436, separate study, PXD045835); Mol Oncol method paper (PMC12330945); Ladipo-Amao dissertation (hdl 10713/23839). No journal article for this study was found. The PRIDE reference (pmultiqc) is unrelated. The community-annotation lookup failed (listing truncated).

## What would unblock it
Confirmation from the submitters of: replicate type for files 1-3; compound concentration and isomer; instrument model; digest enzyme and search settings; and complete copies of the two truncated files.

## Draft kept
PXD062383.sdrf.tsv (with evidence and provenance) passes validation but should not be published until point 1 is settled.

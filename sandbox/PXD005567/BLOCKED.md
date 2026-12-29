# PXD005567: BLOCKED (partial SDRF files available)

Reason: HEK_2, HEK_3, HEK_5 and HEK_6 are light/heavy SILAC mixtures (heavy Lys +6.020, Arg +10.008), and no public source says which sample or treatment is in each channel. The paper and the PRIDE record do not mention SILAC, and the deposited searches contain no heavy modifications.

Unblock: the submitter provides, for those four runs, the sample and treatment in the light and heavy channels and the heavy amino acids used.

## Evidence for the SILAC finding

Peak lists were tested with 165 unmodified tryptic peptides identified in HEK_2. Heavy partners (K+6.020, R+10.008, at least half of the shifted y ions matched) were found as follows:

| run | heavy partners | acquisition name |
|---|---|---|
| HEK_1 | 0 | 11-25B_200315_Q2_normalFCS |
| HEK_2 | 54 | 15_150216_Q2_SILAC |
| HEK_3 | 28 | 150611_Q2sta_LKIM-H_4hr |
| HEK_4 | 0 | 12_200315_Q2_normalFCS |
| HEK_5 | 56 | 18_150216_Q2_SILAC |
| HEK_6 | 57 | 10_20150320_Q2_L-H |

A decoy shift (K+7.013, R+9.017) gave at most 6.

## Partial files (not in PXD005567.evidence.json)

- PXD005567-gstkinase (10 runs, complete for that experiment; has its own evidence and provenance)
- PXD005567-ratbrain (3 runs, complete for that experiment; has its own evidence and provenance)
- PXD005567-hek293 (HEK_1 and HEK_4 only; evidence carries the blocker, no provenance record)

## Public sources checked

- PRIDE project record and file list, deposited mzIdentML search settings, one mzTab, peak lists and their headers
- Paper PMID 28834300 (PMC6349142) and its Supporting Information tables and figures in .docx (the .pptx and .doc files were not read)
- Earlier paper of the same group, PMID 27621207 (PMC5215842): no SILAC mentioned
- A Europe PMC search for a SILAC study of Kv7.2 by the lab returned nothing

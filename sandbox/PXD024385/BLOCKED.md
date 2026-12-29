Reason: no-channel-map
Unblock: authors state which time point was in each of TMT channels 126 to 130C (and whether the sixth point is 40 or 45 min).

PXD024385 is the total-proteome arm of the THP-1 IL-33 time course (companion phosphoproteome PXD028673): three TMT 10plex sets, 12 fractions each, 36 RAW files.

Checked (public sources):
- https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD024385
- PMC8749991 and its supplements. Figure 2A is the only channel map. Its tube labels are 126, 127N, 127C, 128N, 129N, 129C, 130N, 130C, 131 (128C missing).
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/02/PXD024385/ (IL33_BR_Total.msf and the mzML): channels 126 to 130C carry signal, 131 does not. The figure's labels therefore cannot be right as printed.

Candidate, NOT verified and not written to the SDRF: 126 untreated, 127N 5, 127C 10, 128N 15, 128C 30, 129N 40/45, 129C 60, 130N 120, 130C 240 min. A partial comparison of reporter ratios with Supplementary Table S3 is compatible with this, but weakly.

The draft SDRF (324 rows) has replicate, fraction, file and channel columns; treatment and sampling time are "not available".

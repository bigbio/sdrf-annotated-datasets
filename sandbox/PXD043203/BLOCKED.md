# PXD043203: blocked

Reason: spec-limitation. After one repair pass, the second independent review failed: 11 low-voltage native infusion rows use the parent term "Proteomics data acquisition method" (PRIDE:0000659). The ms-proteomics template requires a descendant of that term, and no MS1-only or infusion descendant was found in OLS. The validator does not catch this.

Unblock: request a PRIDE ontology term for MS1-only / infusion acquisition (or a curator decides which term applies), update the 11 rows and have the file reviewed again.

The review found files, sample mixtures, dates, scan ranges and static collision voltages of the 23 runs in agreement with the raw headers and the paper (PMC10813730).

Sources:
- https://www.ebi.ac.uk/pride/archive/projects/PXD043203
- https://europepmc.org/article/PMC/PMC10813730

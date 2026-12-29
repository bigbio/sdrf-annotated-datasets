# PXD001502 blocked

Reason: iTRAQ 8-plex study (78 fraction runs, one labelled set) with no channel-to-sample map in any source that was read; CML and normal donor samples cannot be assigned to channels 113-121.
Unblock: The submitters provide the donor / condition (CML or normal) for every iTRAQ channel, including unused channels and the sample excluded for poor labelling.

## What was checked
- PRIDE project record and full file list (78 raw files, one Proteome Discoverer .msf, one .pep.xml).
- Publication (PMC4913876, author manuscript full text) and its supplementary files (tables, legends, figures that bear on the MS data).
- Deposited .msf (Proteome Discoverer 1.3 parameters): iTRAQ 8plex, ratio 113/115, no sample or channel names; .pep.xml has no sample names.
- Sibling project PXD001504 PRIDE XML: searched for sample and reporter annotations, none found. Sibling records PXD001503, PXD001504: no channel map in the descriptions or design files listed.
- sdrf-tools channel-evidence could not complete (network read failures, two attempts); its sources were inspected by hand instead.
- Not read: the large ProteinPilot XML of PXD001503 and the raw files.

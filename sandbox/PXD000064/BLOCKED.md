# PXD000064 - BLOCKED (curation label rule)

HIV-1 MN virions produced by H9 T cells, density-modification purified, separated into 37 reversed-phase fractions and analysed label free on an LCQ ion trap (37 mzXML files in DMPurified.zip). Linde et al., J Proteome Res 2013, PMC4065613.

Reason: a complete draft (37 rows) passes the validator, but `sdrf-tools rules` returns one blocker (and `reconcile` the same) because the PRIDE record names iTRAQ. In the paper iTRAQ was used only for a separate MALDI TOF/TOF experiment that is not deposited; the Methods for the LCQ fractions have no labelling step and the deposited search has no iTRAQ modification.

Unblock: a curator accepts the label-free exception (which the rule text allows when the methods show it) or the PRIDE record is corrected; then send the draft to independent review.

Checked: PRIDE record and file list, ZIP member listing, PMC article and supplemental figure, deposited pepXML, headers of two mzXML files.

https://www.ebi.ac.uk/pride/archive/projects/PXD000064

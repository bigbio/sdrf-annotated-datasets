# PXD042225 (bottom-up SDRF only)

Reason: spec-limitation. The two Glu-C runs contain both HCD and EThcD scans; ms-proteomics 2.0.0 declares comment[dissociation method] single-valued and sdrf-tools build refuses a second column, so those cells are "not available".
Unblock: allow a repeated comment[dissociation method] in sdrf-tools build or the ms-proteomics template, then rebuild (curator).

Checked: instrument method and Byonic results of the deposit (https://www.ebi.ac.uk/pride/archive/projects/PXD042225).
The native and rat SDRFs are not affected.

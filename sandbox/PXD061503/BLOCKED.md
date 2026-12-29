# PXD061503

Reason: spec-limitation. The runs are MS1-only ion mobility measurements of intact analytes, and no truthful value exists for the required comment[proteomics data acquisition method].
Unblock: A CV term for MS1-only acquisition, or a permitted reserved word for this column (curator / specification).

- PRIDE lists VTDAT.zip (641 Waters .raw folders) and a 1-byte VTdata.search. Vendor data are present.
- One run in each of 40 run folders was checked: all declare a single TOF MS function.
- Analytes: poly(L-lysine) G5 dendrimer (synthetic, not a protein), ubiquitin, beta-casein, alpha-synuclein, at several drift-gas temperatures. The organism must be set per analyte; the project-level Homo sapiens does not apply to all of them.
- Also to settle if unblocked: two runs under Ubiquitin-VT/295K/G2 report SYNAPT-G2, while PRIDE lists only Q-Tof Ultima.

Sources:
- https://www.ebi.ac.uk/pride/archive/projects/PXD061503
- https://doi.org/10.1038/s41467-025-59065-x (PMC12052783)
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/02/PXD061503/VTDAT.zip

# PXD074784 - BLOCKED (intact-mass runs cannot be encoded)

Horse myoglobin and human RhoA with Togni cross-linkers, drafted as three SDRFs (xlms, control, intact) covering all 24 raw archives.

Reason: the four intact-mass runs are MS1-only, and no valid value exists for `comment[proteomics data acquisition method]`; the draft's `NT=MS1-only acquisition;AC=PRIDE:0000659` fails live validation. The first independent review failed all three files. The xlms and control files were repaired (collision energy 72.25 eV, reaction temperature) and have not had a second review.

Unblock: a PRIDE term for MS1-only acquisition, or a curator decides to publish the xlms and control files without the intact one; then have them reviewed again.

Also: the cross-linker uses the generic `XLMOD:00004`; `sdrf-tools reconcile` reports a trypsin finding that the reviewer judged a false positive.

https://www.ebi.ac.uk/pride/archive/projects/PXD074784

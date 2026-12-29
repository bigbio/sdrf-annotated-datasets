# PXD000848 annotation blocked

PXD000848 (iTRAQ membrane and nuclear fractions of glioma WHO grades II–IV, chromosome 12 missing-protein mapping) has no vendor RAW in the deposit. PRIDE classifies seven converted mzML/mzData files as RAW.

The channel and run map is not available:
- Converted headers expose `sourceFile` names but not an iTRAQ reporter-channel to tumor/control or grade key.
- The complete grade IV search export names eight original search runs; only one mzData conversion is deposited for that group.
- A related grade IV membrane paper (PMC3433906) has a channel map for its own experiment; equivalence to this deposit is unverified.

**Evidence checked:** accession-bound PRIDE project/files JSON; mzML/mzData headers (first 200 KiB); grade IV `.pep.xml` headers; campaign note at https://github.com/thanadol-git/NordicSDRF/blob/codex/india-lowest-20/results/india/sandbox/PXD000848/README.md

**To unblock:** vendor RAW (or a verified conversion-to-run map covering all eight grade IV search runs) plus an iTRAQ channel-to-sample key that applies to this PXD.

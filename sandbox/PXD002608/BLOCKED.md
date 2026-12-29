# PXD002608 annotation blocked

PXD002608 (Channa striatus liver heat-stress gel spots; 26 RAW-classified spectra plus a gel TIFF) has no spectrum-to-spot/condition key.

- All 26 `ppw_*.txt` names parse into C/E/F/A prefixes and spot numbers.
- The deposited gel TIFF shows CHL/HL labels but no legend linking those labels to spectrum filename prefixes, fish/pools, or exposure groups.
- A 26-row SDRF draft passed machine validation and failed independent review twice for the missing biological mapping.

**Evidence checked:** PRIDE project/files JSON; gel TIFF identity (URL, length, SHA-256); PubMed 27058960; campaign note at https://github.com/thanadol-git/NordicSDRF/blob/codex/india-lowest-20/results/india/sandbox/PXD002608/README.md

**To unblock:** a crosswalk from spectrum filenames to gel spots and to fish/pool/exposure groups (sample sheet, figure legend, or authors).

# PXD003056 annotation blocked

PXD003056 (SWATH-MS nuclear and cytoplasmic fractions of rat Sertoli cells; 36 `.wiff` runs in four ZIPs) has a complete run-to-replicate map, but no validated SDRF.

- ZIP central directories encode the four age/fraction groups and `replicate_<biological>.<technical>` coordinates; 36 internal `.wiff` names match the published 3 biological × 3 technical design.
- Three `.wiff.scan` companion names differ from their paired `.wiff` names.
- A locally built draft reconciled those runs but offline `parse_sdrf` rejected both generic DIA and SWATH acquisition terms (twice). Wistar produced an ontology-cache warning. No independent review was run.

**Evidence checked:** PRIDE project/files JSON; ZIP central directories via HTTP byte ranges; PMC5397609; campaign note at https://github.com/thanadol-git/NordicSDRF/blob/codex/india-lowest-20/results/india/sandbox/PXD003056/README.md

**To unblock:** an acquisition-method term accepted by `parse_sdrf` / BigBio CI for these SWATH runs, plus independent review of the 36-row draft.

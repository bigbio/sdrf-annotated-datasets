# PXD002760 annotation blocked

PXD002760 (human muscle biopsies; 12 RAW fractions, iTRAQ 4-plex) has fraction-to-MSF mapping but no disease-to-channel key.

- All 12 RAW files are present in the deposited Proteome Discoverer MSF (`Myo_bRPLC_all_fractions.msf`).
- Inspected MSF metadata verifies reporter channels 114–117 and a reported 117/115 ratio.
- The PRIDE record lists dysferlinopathy, inflammatory myopathy, distal myopathy with rimmed vacuoles, and controls; the inspected tables do not assign those conditions to channels. The selected ratio is not a control identity.

**Evidence checked:** PRIDE project/files JSON; MSF FileInfos / ProcessingNodeParameters via HTTP byte ranges; campaign note at https://github.com/thanadol-git/NordicSDRF/blob/codex/india-lowest-20/results/india/sandbox/PXD002760/README.md

**To unblock:** an iTRAQ 114–117 to disease/control mapping from mqpar/PD study files, a supplement, or the authors.

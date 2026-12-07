# BLOCKED: IPX0010467000 (PXD058714) — shControl vs shPSMB10 mapping missing

No SDRF is provided. The ten runs carry only serial lab IDs, so the knockdown group of each file is unknown.

## What the deposit contains

- 10 raw files `HFX2_FFRA21H003821-1A.raw` … `HFX2_FFRA21H003830-1A.raw` on a Q Exactive HF-X.
- Description: THP-1 cells with lentiviral PSMB10 knockdown vs a control group.
- Search: Proteome Discoverer, 10 ppm / 0.02 Da, carbamidomethyl fixed, oxidation/acetylation/Met-loss and TMT/iTRAQ labels variable.

## Why no SDRF

No file name or sample sheet identifies which of the ten runs are shControl and which are shPSMB10, nor the replicate structure. The description mentions TMT/iTRAQ labels as possible modifications but gives no plex or channel map, so comment[label] is also undecidable.

## Unblock

A per-file table giving group (shControl / shPSMB10), replicate and label (label-free or the TMT/iTRAQ channel).

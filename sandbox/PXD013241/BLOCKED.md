# PXD013241 BLOCKED: second independent review failed on the evidence record

## Reason
Two agent reviews failed the annotation. The first found the chromatography duration taken from the programmed method length.
It was repaired with per-run values read from the raw headers. The second review confirmed the SDRF values but found that the
evidence manifest was not fully updated:

- Important: claim c24 still states 7200 s from the programmed method, so no listed source supports the 24 per-run durations
  (7199.299 s to 7201.062 s).
- Minor: claims c28 and c29 still carry the old reagent labels (DTT, Iodoacetamide).
- Minor: some source locations point to local evidence files instead of public PRIDE URLs.

Only one repair pass is allowed, so the dataset is held here. All 24 runs are annotated in the draft SDRF.

## What would unblock it
Update c24 with the per-run spans and their source (raw-file run headers on PRIDE), update c28/c29 and the source locations,
record a `revise` provenance entry, and pass a new independent review. No change to the SDRF values was requested.

## Other limitations
Donor disease, age, sex, ancestry and developmental stage, and actual passage numbers, are not available. The related preprint
(doi:10.1101/2022.10.09.511462) could not be retrieved in full (HTTP 429) and may hold them.

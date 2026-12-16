# IPX0005659000 / PXD039098 — scope note (ANNOTATED, review pending)

Shipped SDRF: `datasets/IPX0005659000/IPX0005659000.sdrf.tsv`
40 rows x 32 columns, `ms-proteomics@1.1.0`, lf-sha256
`622c6f7f10b6a78139da399339ac79c14bf8ea3802a590f6c2a0afdbff0bdc4f`,
tracked with `review-gate track`; independent review is the orchestrator's step.

## Scope

iTRAQ 8-plex proteomics of the vitamin C fermentation coculture
*Ketogulonicigenium vulgare* 25B-1 + *Bacillus pumilus* SY-A9 (Zhang & Lyu 2023,
PMC10070982). Two fermentation time points (18 h, 40 h) x two iTRAQ tags
(113/114 and 115/116), each measured in ten high-pH RP-HPLC fractions
(1.raw … 10.raw): 4 sources x 10 fractions = 40 rows. Factor value[sampling time].

## Evidence gaps carried into the manifest

- `download.iprox.cn` was in a TLS outage for the whole run, so the four deposited
  Proteome Discoverer exports (the only place a per-channel sample map could be decoded)
  and the subproject PX XML were not read. The channel map ships from the deposit's own
  sentence — "K. vulgare + B. pumilus18 (tags 113 and 114) and … 40 (tags 115 and 116)" —
  plus iProX `sampleVal=4` / `replicateVal=2`. Resume: run
  `scratchpad/IPX0005659000/fetch_deposit.py`, then `decode_xlsx.py` on the xlsx; if the
  quant columns disagree with the tag-pair reading, rebuild from
  `scratchpad/IPX0005659000/samples.tsv` (never edit the SDRF).
- Raw headers unread: the exact Q Exactive variant was not confirmed from the file; four
  deposited sources name plain Q Exactive (MS:1001911).
- `characteristics[organism]` = `mixed culture` (coculture broth; the template carries one
  organism slot). Both species and NCBITaxon ids are recorded in the evidence manifest.

No deposit defect was found: nothing in the record contradicts the annotation, and the
missing reads are a network failure, not a missing deposit field.

## Sources used

iProX project/subproject JSON (`www.iprox.cn`), ProteomeCentral PROXI + PX XML for
PXD039098, Europe PMC full text PMC10070982. Working files, validation transcript, evidence
manifest and status live in
`D:\github\sdrf-skills\annotations\iprox-liang\scratchpad\IPX0005659000\`.

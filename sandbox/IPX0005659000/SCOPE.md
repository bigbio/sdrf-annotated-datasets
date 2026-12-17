# IPX0005659000 / PXD039098 — scope note (ANNOTATED, approved)

Shipped SDRF: `datasets/IPX0005659000/IPX0005659000.sdrf.tsv`
80 rows x 32 columns, `ms-proteomics@1.1.0`, lf-sha256
`e9c58e663b976e7563e9e8ccc9b2e9f6987f769583fae8b98cf080eb0c6071fe`,
reviewed and approved under a hash-bound receipt (`independent-IPX0005659000`).

## Scope

iTRAQ 8-plex proteomics of the vitamin C fermentation coculture
*Ketogulonicigenium vulgare* 25B-1 + *Bacillus pumilus* SY-A9 (Zhang & Lyu 2023,
PMC10070982). Eight iTRAQ channels (113-121, one per source) and ten high-pH RP-HPLC
fractions (1.raw … 10.raw): **8 sources x 10 fractions = 80 rows**. Sampling time is
stated for four sources only — A1/A2 = 18 hour, B1/B2 = 40 hour — while C1/C2/D1/D2
carry `not available`; `factor value[sampling time]` mirrors that characteristic
cell-for-cell, including the sentinel.

## Evidence gaps carried into the manifest

- `download.iprox.cn` was in a TLS outage for the whole run, so the four deposited
  Proteome Discoverer exports (the only place a per-channel sample map could be decoded)
  and the subproject PX XML were not read. The channel map ships from the deposit's own
  sentence — "K. vulgare + B. pumilus18 (tags 113 and 114) and … 40 (tags 115 and 116)" —
  plus iProX sample/replicate counts. To re-check when the host is healthy: enumerate the
  deposited Proteome Discoverer exports with `sdrf-tools iprox-files IPX0005659000 --mode all`,
  download them over HTTP Range, read the per-channel quant columns of each workbook, and
  compare **all eight channels (113-121)** with the shipped SDRF. The published sentence
  describes only tags 113-116, so it cannot settle 117-121; if any channel disagrees with the
  shipped map, rebuild that map from the workbook columns rather than editing the shipped SDRF
  in place.
- Raw headers unread: the exact Q Exactive variant was not confirmed from the file; four
  deposited sources name plain Q Exactive (MS:1001911).
- `characteristics[organism]` = `mixed culture` (coculture broth; the template carries one
  organism slot). Both species and NCBITaxon ids are recorded in the evidence manifest.

No deposit defect was found: nothing in the record contradicts the annotation, and the
missing reads are a network failure, not a missing deposit field.

## Sources used

iProX project/subproject JSON (`www.iprox.cn`), ProteomeCentral PROXI + PX XML for
PXD039098, Europe PMC full text PMC10070982. Working files, the validation transcript and the evidence manifest are local review artifacts and are not part of this repository; the decisions they record are summarised in this note.

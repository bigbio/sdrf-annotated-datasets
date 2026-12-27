# PXD008743: BLOCKED (duplicate of PXD008132)

## Reason
PXD008743 holds the same raw data as PXD008132, which already has an SDRF in
bigbio/sdrf-annotated-datasets (datasets/PXD008132/PXD008132.sdrf.tsv, 48 data rows,
24 runs x SILAC light/heavy). A second SDRF would register one experiment twice.

## Public evidence
- File lists: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD008743/files/all and
  https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD008132/files/all
  All 24 RAW files (POK20150307_TG_E6APSILAC_totalr{1-3}-{1-8}.raw) have identical names,
  sizes and checksums in both.
- Project records: same title and sample and data processing protocols; each lists the other under
  otherOmicsLinks; both cite PMID 29463595, DOI 10.1074/mcp.ra117.000504.
- The deposits differ in their search outputs only (PXD008743: MaxQuantResults.zip and
  MaxQuant_1.5.2.8.rar; PXD008132: txt.zip, and an SDRF that was not consulted).

PXD008708, checked as requested, is an unrelated study (Staphylococcus aureus, Synapt G2 MSE,
PMID 30540769).

## What would unblock
A maintainer decision that PXD008743 should have its own SDRF despite the identical raw files
(for example as a mirror of the PXD008132 annotation with PXD008743 file URIs).

## Not done
No SDRF, evidence manifest or provenance record was produced, so no validation was run.
The paper and supplement were not read, and the existing PXD008132 SDRF was not reviewed.
It declares SDRF version v1.1.0, so it would need an upgrade to v2.0.0 if it is revised.

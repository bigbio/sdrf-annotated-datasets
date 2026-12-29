# BLOCKED: PXD059059 (sandbox preservation)

**Status:** BLOCKED — missing TMT10plex channel-to-sample map.

This directory preserves a best-effort DRAFT SDRF for sandbox/PXD059059/ only. It is **not** for `datasets/` and has **not** been reviewed or approved.

- Draft SDRF: `PXD059059.sdrf.tsv` (250 rows × 45 columns; 25 RAW fractions × 10 canonical TMT10plex channels)
- Evidence manifest: `PXD059059.evidence.json` (schema-check, manifest-coverage, manifest-scope pass)
- Validation record: `PXD059059.validation.txt`
- Provenance: `PXD059059.provenance.json` (single agent `annotate` entry; no review entry)
- Full report: `PXD059059.report.md`
- Supporting evidence: `evidence/` (PRIDE record/files, paper, supplements, all-25 RAW header summaries + range reads, all-25 pepXML search summaries + range reads, channel-map check)

**Why blocked:** PXD059059 has 10 described AML191 samples (100 nM FHD-286 at 0, 8, 16, 24, 48 h in duplicate) in TMT10plex fractions, but no source gives the channel→sample map. Source names `PXD059059_unmapped_TMT126` … `PXD059059_unmapped_TMT131` are explicit placeholders, not biological identities; treatment/sampling time/sample group/genotype are `not available` and factor columns are omitted.

**Unblock:** provide the TMT10plex channel→sample map for the 10 AML191 samples (and confirm TMT10 vs PRIDE-prose TMT16plex and 25 raw files vs 24 protocol pools). See `PXD059059.report.md` for conflicts and limitations.

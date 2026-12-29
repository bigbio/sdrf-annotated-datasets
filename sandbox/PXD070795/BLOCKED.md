# PXD070795 — BLOCKED

`PXD070795` is held in `sandbox/PXD070795/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- **Status:** ANNOTATED (review pending maintainer review)

## Uncertain values and open items

1. **TPP channel-to-temperature mapping:** only TMT126 = 37 °C is supported; remaining channel assignments unresolved. Candidate sources to settle: authors' TPP R input / Proteome Discoverer study design with channel-temperature table.
2. **TPP vehicle solvent:** TPP Methods says "vehicle"; DMSO is identified as vehicle in DIA Results; TPP vehicle rows are assigned `dimethyl sulfoxide` by inference.
3. **DIA replicate token order:** filenames `DIA-<condition>-<1|2>-R<1..5>.raw`; R1–R5 mapped to biological replicates 1–5 and leading 1/2 to technical replicates 1–2 based on paper quintuplicate/two technical replicates and Fig2/Fig3 five BioReplicates. Confirm with an author sample sheet.
4. **TPP modification roles:** separate label-check paragraph says TMT tags variable; main PD Data processing Methods says TMT6plex (N, K) fixed, oxidation M variable. M

## Files

- `sandbox/PXD070795/BLOCKED.md` — this note
- `sandbox/PXD070795/PXD070795.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD070795/PXD070795.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD070795/PXD070795.provenance.json` — local draft artifact, preserved for reference only

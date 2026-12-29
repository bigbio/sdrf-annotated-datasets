# IPX0012974000 — BLOCKED (no-sample-map)

Reason: **no-sample-map** — the two deposited raw files `23NP42260002.raw` and
`23NP42260004.raw` carry no sample name, and no public source assigns either file to
control or NET. The Ctrl/NET assignment in the draft SDRF rests on iProX file-list order
and result-table ordering, not on primary evidence. With one run per condition, a wrong
pairing swaps the whole comparison.

**Unblock:** the submitter supplies a sample sheet or acquisition metadata linking each
raw file (`23NP42260002.raw`, `23NP42260004.raw`) and result summary
(`Ctrl_his-proSummary.txt`, `NET_his-proSummary.txt`) to Ctrl or NET.

## Checked

- **iProX project/subproject** (`IPX0012974000` / `IPX0012974001`): the XML and file list
  list `23NP42260002.raw`, `23NP42260004.raw`, `Ctrl_his-proSummary.txt`,
  `NET_his-proSummary.txt` and `IPX0012974001.xml`; protocols are empty and the raw file
  names are opaque; no condition label is attached to either raw file.
- **Raw headers** (HTTP Range: first 4 MiB and last 1 MiB of each `.raw`): both headers
  contain the instrument method (`Orbitrap Exploris 480`, HCD `30 NCE`) but no sample
  name, condition, or original sample label. Searching the printable/UTF-16LE strings
  found no `Ctrl`/`NET`/sample filename association.
- **Result tables** (`Ctrl_his-proSummary.txt`, `NET_his-proSummary.txt`): the deposited
  files are BGI proteinSummary tables (596 vs 692 protein groups; max Peptide_Query
  52454 vs 56947). Neither names a raw file, and they contain no spectrum-level
  coordinates or provenance that could be matched against `23NP42260002.raw` or
  `23NP42260004.raw`; the identifiers in the two tables cannot be tied to either raw
  file from public data.
- **Paper and supplement** (JCI 2026, DOI `10.1172/JCI190557`, PMC12721893 and
  supplemental methods): no raw filenames and no per-file condition mapping.
- **Deposited search parameters:** no search-parameter file or search engine output
  linking raw files to result tables is deposited.

## Files

- `sandbox/IPX0012974000/IPX0012974000.sdrf.tsv` — draft preserved for reference only;
  do not promote to `datasets/` until the raw-to-condition map is resolved.
- `sandbox/IPX0012974000/IPX0012974000.evidence.json` — evidence manifest with the
  `no-sample-map` blocker.
- `sandbox/IPX0012974000/IPX0012974000.provenance.json` — original annotation provenance.

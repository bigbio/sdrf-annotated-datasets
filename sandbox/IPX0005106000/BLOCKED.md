# BLOCKED: IPX0005106000 — sandbox draft, do not promote yet

Work-in-progress SDRF for PXD037016 (iProX IPX0005106000): proteomic analysis of *Nemopilema
nomurai* venom-induced dermatitis in mouse skin. It passes `parse_sdrf validate-sdrf` (warnings
only), `structure`, `check` and `score` 100/100, but the independent review found a blocker.

## File

`IPX0005106000.sdrf.tsv` — 12 rows x 31 columns (one per deposited `.d.zip`). `txt.zip` is a search
output, not a run.

## Verified from the accessible record

- *Mus musculus*, back skin tissue; male ICR mice.
- Four groups (NnNV, NnNV-B, B, PBS), three replicates each = 12 samples.
- Label-free LC-MS/MS (description).
- Every `comment[data file]` matches a deposited `.d.zip` name verbatim.

## Blocker (unresolved)

The record declares **Q Exactive (MS:1001911)**, a Thermo instrument that writes `.raw`, but all
12 deposited files are **Bruker `.d.zip`**. `sdrf-tools reconcile` reports
`instrument_cannot_write_these_files` as a BLOCKER. The true instrument/acquisition cannot be
determined from the deposit.

## Other provisional / open items

1. `comment[proteomics data acquisition method] = Data-dependent acquisition` — carried from the
   prior annotation; the deposit states no acquisition mode.
2. `comment[cleavage agent details] = Trypsin` — not stated; carried from the prior annotation.
3. `characteristics[treatment]` labels were written as "PBS control / B control / NnnNV venom /
   NnnNV venom + B"; the record uses NnNV / NnNV-B / B / PBS. The descriptive rewrite should be
   replaced by the submitter's labels.
4. `characteristics[disease] = not available` although the title says "venom induced dermatitis";
   the disease field needs a term (e.g. dermatitis) for the venom groups and `normal` for controls.
5. Search modifications and mass tolerances are `not available`.

## Independent review

One fresh, isolated reviewer: **FAIL** — 1 blocker (instrument/file-format contradiction) and
4 important findings (DDA, Trypsin, treatment labels, disease). Spec compliance, ontology,
file mapping and design consistency passed.

## What would unblock

The paper/Methods, the raw file metadata (true instrument), or the iProX sample sheet. Then correct
the instrument/acquisition, enzyme, treatment labels, disease and search parameters, re-validate,
dispatch a fresh review and promote the file to `datasets/`.

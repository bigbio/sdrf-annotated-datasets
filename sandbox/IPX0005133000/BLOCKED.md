# BLOCKED: IPX0005133000 — sandbox draft, do not promote yet

Work-in-progress SDRF for PXD037211 (iProX IPX0005133000): integrated proteome/transcriptome of
serially passaged human umbilical cord mesenchymal stem cells (hUMSCs). It passes
`parse_sdrf validate-sdrf`, `sdrf-tools structure`, `sdrf-tools check` (CLEAN) and `score` 99/100,
but the review found the design variables and search parameters unverified.

## File

`IPX0005133000.sdrf.tsv` — 90 rows x 32 columns (one per deposited `.raw` file). The deposited
`mqpar.xml` is a search-engine output, not a run, and is not annotated.

## Verified from the accessible record

- *Homo sapiens*; umbilical cord (UBERON:0002331); mesenchymal stem cell (CL:0000134); cell.
- Instrument LTQ (MS:1000447).
- 90 raw files named `LLK-1..LLK-90` (+ inconsistent suffixes `_1`, `-1`, timestamp).
- Every `comment[data file]` matches a deposited raw name verbatim.

## Provisional / unverified

1. **Passage number `1..90`**: taken only from the LLK-N filename index. The paper/sample sheet
   does not state the passage number, donor or replicate grouping; the LLK identifier is assumed
   to be the serial passage/sample index.
2. **Trypsin**: the digest is not stated in the deposit; carried from the prior annotation.
   `sdrf-tools reconcile` reports `cleavage_agent_unsupported`.
3. **Label-free**: no quantification method is stated; carried from the prior annotation.
4. **DDA**: a MaxQuant `mqpar.xml` is deposited (DDA workflow), but `download.iprox.org` is
   unreachable, so the acquisition mode could not be read.
5. Search modifications and mass tolerances are not available; `convert-openms` cannot convert.

## Why it is blocked

The publication is pending (no full text/sample sheet), and the deposited `mqpar.xml` could not be
downloaded. No accessible primary source resolves the passage/replicate design or the search
parameters.

## Independent review

One fresh, isolated reviewer: **FAIL**, 4 important findings (provisional passage factor, Trypsin,
label-free, DDA), no blocker. Spec compliance, ontology integrity, file mapping, design consistency
(90 samples / 90 factor levels) and deterministic validation passed.

## What would unblock

- The paper / sample sheet mapping LLK IDs to passage, donor and replicate; or
- the deposited `mqpar.xml` (enzyme, modifications, tolerances, experiment names).

Then correct the values, re-validate, dispatch a fresh review and promote the file to `datasets/`.

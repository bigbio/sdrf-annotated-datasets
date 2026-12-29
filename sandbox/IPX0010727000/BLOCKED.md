# IPX0010727000 (PXD059404) — BLOCKED

- iProX: IPX0010727000 — https://www.iprox.cn/page/project.html?id=IPX0010727000
- ProteomeXchange: PXD059404 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD059404

## Status

**BLOCKED — no SDRF generated.**

## Dataset

Lusutrombopag against *Staphylococcus aureus*. Subproject IPX0010727002 holds 12 runs in four arms of
three: `20240626-SA113-D16-1..3`, `20240626-SA113-DMSO-1..3`, `20240909-LCC-16-1..3` and
`20240909-LCC-D-1..3`.

## Why it is blocked

The four arms and their triplicates are readable, but the required acquisition metadata is absent:
the iProX subproject has no experiment or informatics protocol, the instrument field is empty, and
PROXI returns an empty record for this accession. `comment[instrument]` and
`comment[proteomics data acquisition method]` are required columns that accept no sentinel, so they
cannot be filled without guessing.

## What would unblock it

The instrument and acquisition method (plus the search settings) from the deposit, a publication, or
a sample sheet; the run-to-arm mapping itself is already clear from the file names.

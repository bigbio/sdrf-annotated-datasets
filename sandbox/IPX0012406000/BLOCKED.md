# IPX0012406000 (PXD065540) — BLOCKED

- iProX: IPX0012406000 — https://www.iprox.cn/page/project.html?id=IPX0012406000
- ProteomeXchange: PXD065540 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD065540

## Status

**BLOCKED — no SDRF generated.** The 24 deposited runs cannot be mapped to the 16 quantified TPP
conditions.

## Dataset

Thermal proteome profiling (TPP) of ASK1-homodimerisation disruption: mouse cells treated with DMSO
(Blank) or compound, eight temperature points (37-67 C), 24 raw runs named `7S44-1-1` to `7S44-1-24`
on an Orbitrap Astral.

## Why it is blocked

1. The deposited `search.txt` matrix has exactly 16 sample columns (`blank_37`..`blank_67`,
   `cmpd1_37`..`cmpd1_67`), while 24 raw runs are deposited; eight runs are unaccounted for and
   nothing says what they are.
2. All runs share the `7S44-1-` prefix and differ only by a trailing number; no file states which
   number is which group and temperature, so a run-to-condition map would be guesswork.
3. PROXI records the publication as pending, and Europe PMC searches for this study return unrelated
   ASK1 papers.

## What would unblock it

A sample sheet or the TPP run table mapping each raw run to its group (Blank/compound) and
temperature, and identifying the eight extra runs.

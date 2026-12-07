# IPX0012406000 (PXD065540) — BLOCKED

- iProX: IPX0012406000 — https://www.iprox.cn/page/project.html?id=IPX0012406000
- ProteomeXchange: PXD065540 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD065540

## Status

**BLOCKED — no SDRF generated.** The 24 deposited runs cannot be mapped to the 16 quantified TPP
conditions, and eight runs are unaccounted for.

## Dataset

Thermal proteome profiling (TPP) of an allosteric ASK1-homodimerisation disruptor. The project
description names the compound: **H43**, an allosteric disruptor of ASK1 homodimerisation with
anti-inflammatory activity in endotoxaemia and MASH models. Protocol: cells treated with DMSO
(Blank) or compound at 10 uM, split into 8 temperature points (37, 42, 46, 50, 54, 58, 62, 67 C),
bead-based LysC/trypsin digestion, TPP melting-curve fitting. Mouse; Orbitrap Astral; 24 raw runs
named `7S44-1-1` to `7S44-1-24` (each ~5.6-6.3 MB).

## Why it is blocked

1. **24 runs against a 16-condition design.** The protocol aliquots 8 Blank and 8 compound samples
   (16), and the deposited `search.txt` carries exactly 16 sample columns: `blank_37` … `blank_67`
   and `cmpd1_37` … `cmpd1_67` (22 columns total: 6 metadata + 16 quantities). The deposit holds 24
   raw files, so eight runs belong to something the record never names (repeat injections, a second
   replicate set, or runs outside the TPP analysis).
2. **No run-to-condition token anywhere.** Every run is `7S44-1-<n>`; the XML carries 24 raw URIs and
   no SampleList; `search.txt` has no run-name column; file sizes (5.6-6.3 MB) form no 16/8 split and
   upload timestamps are sequential in deposit order. Nothing states which `<n>` is Blank or Cmpd, or
   which temperature it belongs to.
3. **No publication.** PROXI records the publication as pending. Targeted Europe PMC searches — the
   exact title, "ASK1 homodimerization", "thermal proteome profiling" AND ASK1, "H43" AND ASK1, and
   ASK1/allosteric/homodimer — return no paper for this study, so Methods cannot supply the map.

## Sources exhausted

- iProX project and subproject records (full protocols, all 24 file entries with sizes and timestamps)
- Deposited `search.txt` (all 22 columns enumerated; 3928 protein groups; 16 TPP conditions)
- Deposited `IPX0012406001.xml` (24 raw URIs, no sample list)
- PROXI record (species mouse, instrument Orbitrap Astral, publication pending)
- Europe PMC: five targeted queries (title, ASK1 homodimerisation, TPP+ASK1, H43+ASK1, allosteric
  homodimer) — no matching publication

## What would unblock it

A sample sheet or the TPP/Spectronaut run table mapping each of the 24 raw runs to its group
(Blank versus H43) and temperature, and stating what the eight extra runs are.

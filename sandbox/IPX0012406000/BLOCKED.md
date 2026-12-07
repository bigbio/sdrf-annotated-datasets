# IPX0012406000 (PXD065540) — BLOCKED

- iProX: IPX0012406000 — https://www.iprox.cn/page/project.html?id=IPX0012406000
- ProteomeXchange: PXD065540 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD065540

## Status

**BLOCKED — no SDRF generated.** The 24 deposited runs resolve to 3 acquisition sets of 8
temperature positions, but the quantified matrix names only 2 groups (Blank, Cmpd1); nothing in
the record says which set is which, or what the third set is.

## Dataset

Thermal proteome profiling (TPP) of an allosteric ASK1-homodimerisation disruptor. The project
description names the compound: **H43**, an allosteric disruptor of ASK1 homodimerisation with
anti-inflammatory activity in endotoxaemia and MASH models. Protocol: cells treated with DMSO
(Blank) or compound at 10 µM, split into 8 temperature points (37, 42, 46, 50, 54, 58, 62, 67 °C),
bead-based LysC/trypsin digestion, TPP melting-curve fitting with the Bioconductor TPP package.
Mouse; Orbitrap Astral; 24 raw runs `7S44-1-1` … `7S44-1-24`, each **5.58–6.33 GiB** (total
145.3 GiB per the iProX API).

Raw headers were read from the opening region of partial downloads (a full raw is ~6 GiB). All
three headers inspected — `7S44-1-1`, `7S44-1-2`, `7S44-1-24` — are Thermo Astral DIA acquisitions
from method `DIA_ionopticks_100SPD_15min_240K_2Th_3ms_0521.meth`: 15 min, MS1 Orbitrap at 240K over
380–980 m/z, 299 DIA windows of 2 Th, HCD 25 %, Vanquish Neo LC, 96-well plate (ThermoVial96_6mm).

## Why it is blocked

1. **The run count does not match the quantified design.** The protocol aliquots 8 Blank and 8
   compound samples (16), and `search.txt` carries exactly 16 sample columns — `blank_37` …
   `blank_67` and `cmpd1_37` … `cmpd1_67` (22 columns: 6 metadata + 16 quantities over 3928 protein
   groups). The deposit holds **24** raw runs, i.e. three sets of eight, not two.
2. **The raw headers expose the set structure but not the condition.** The Thermo sample-extension
   block preserves the original acquisition names and sequence rows:
   `7S44-1-1` = `1_8` (row 8, vial B8), `7S44-1-2` = `1_7` (row 7, vial B7),
   `7S44-1-24` = `3_8` (row 24, vial D8). So the deposit is 3 sets (`1_*`, `2_*`, `3_*`) × 8
   temperature positions, laid out on plate rows B–D. The original names encode only set number and
   temperature position — never Blank versus Cmpd — and the `Sample Name` / Study / Client fields are
   empty. Which set is Blank, which is Cmpd1, and what the third set is remain unstated.
3. **Deposit numbering is not acquisition order.** `7S44-1-1` is sequence row 8 and `7S44-1-2` is
   row 7, so `<n>` cannot be read as a run order either. File sizes (5.58–6.33 GiB) form no 16/8
   split, and the upload timestamps are sequential in deposit order.
4. **No run-level map in any record.** The PX XML lists 24 raw URIs and no SampleList; `search.txt`
   has no run-name column; the iProX API exposes no sample metadata (`groupsInfo` and
   `datasetsInfo` are empty); the iProX subproject page lists files only (26 entries: 24 raw,
   `search.txt`, the XML).
5. **No publication.** The XML records `Publication id="pending"` and PROXI says publication
   pending. Five targeted Europe PMC queries — the exact title, "ASK1 homodimerization", "thermal
   proteome profiling" AND ASK1, "H43" AND ASK1, and ASK1/allosteric/homodimer — return no paper
   for this study, so Methods cannot supply the map.

## Sources exhausted

- `sdrf-tools fetch PXD065540` — PRIDE 404, redirected to iProX (the dataset is iProX-hosted)
- `sdrf-tools curated PXD065540` — no curated annotation
- `sdrf-tools massive-files PXD065540` — no MassIVE copy
- iProX project and subproject API records (protocols, group/dataset fields empty, all 26 files
  with sizes)
- Deposited `search.txt` (all 22 columns enumerated; 3928 protein groups; 16 TPP conditions)
- Deposited `IPX0012406001.xml` (24 raw entries, no SampleList, `Publication id="pending"`)
- Raw headers of `7S44-1-1`, `7S44-1-2`, `7S44-1-24` (method, original names, sequence rows, vials)
- PROXI record (mouse, Orbitrap Astral, publication pending)
- Europe PMC: five targeted queries (title, ASK1 homodimerisation, TPP+ASK1, H43+ASK1, allosteric
  homodimer) — no matching publication

## What would unblock it

The TPP sample sheet or Spectronaut run table mapping each of the 24 raw runs to its group
(Blank versus H43/Cmpd1, plus the identity of the third set) and temperature — i.e. the plate
layout behind rows B–D.

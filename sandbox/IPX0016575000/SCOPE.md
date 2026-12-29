# IPX0016575000 (PXD077123) — annotation scope

Proteomic data of Lycoris longituba under UV-B stress. iProX, 1 subproject
(IPX0016575001), announced 2026-04-14, publication pending.

- SDRF: `datasets/IPX0016575000/IPX0016575000.sdrf.tsv` — 6 rows x 32 columns
- Templates: `ms-proteomics@1.1.0` + `plants@1.1.0` (spec v1.1.0)
- Design: 6 label-free runs, 2 conditions x 3 biological replicates
  (`Con-6h-1..3` = control, `UVB-6h-1..3` = UV-B, 6 h)
- Material: bulb tissue of 1-year-old seedlings, Lycoris longituba (taxid 272140)

## Two decisions a reviewer should look at

1. **Instrument.** The deposit metadata (iProX XML, PROXI, and the protocol prose)
   says *Q Exactive Plus*, with Thermo-specific parameters (70,000 resolution,
   top-20, HCD 27%). The deposited raw files are Bruker `.d` bundles whose own
   `SampleInfo.xml`/`submethods.xml` name the MS method
   `DDA PASEF-standard_1.1sec_cycletime_1400V_moderate.m` under
   `...\OTOF\timsTOF Pro\`, and whose MS method file is
   `microTOFQImpacTemAcquisition.method` (`ImpacTEM Pro Method`, hostname
   `TIMS-PRO`). The SDRF carries `NT=timsTOF Pro;AC=MS:1003005` — raw wins.
2. **Dissociation.** `NT=beam-type collision-induced dissociation;AC=MS:1000422`.
   The Bruker method fragments in a collision cell (collision-cell potentials, ETD
   present only in an unused manual list), which is beam-type CID; `MS:1000133` is
   *resonant* CID and would be the wrong child term. Decisively, the deposited
   MaxQuant search output (`combined.zip!/combined/andromeda/allSpectra.apar`)
   records `fragmentation type=HCD`. The absence of the literal string "HCD" from
   the method file is not evidence against it — HCD is Thermo's trade name for the
   same beam-type activation.

## Evidence used

- `IPX0016575001.xml` (deposited dataset XML): species, file list, `MS:1002864` No PTMs
- iProX project record prose: bulb tissue, 3+3 replicates, DTT/IAA, trypsin, LFQ
- `combined.zip!/combined/txt/summary.txt` (MaxQuant 1.6.17.0): per-raw experiment
  name (the only group map), Trypsin/P, CAM fixed, Ox + Acetyl (Protein N-term)
  variable, TIMS-DDA, multiplicity 1
- `combined.zip!/combined/txt/parameters.txt`: MS/MS tol (TOF) 40 ppm
- `combined.zip!/combined/andromeda/allSpectra.apar`: peptide tol 10 ppm, enzyme, mods
- `13303-LFQ-1_A7_1_16491.d.zip` members: `SampleInfo.xml`, `16491.m/submethods.xml`,
  `16491.m/microTOFQImpacTemAcquisition.method`

No community SDRF existed for either `IPX0016575000` or `PXD077123` on `origin/main`
at dispatch, and PROXI's `sdrf_metadata` is empty.

## Known gaps

- No paper (publication pending); sample-level facts rest on the deposit only.
- `comment[collision energy]` = `not available` (PASEF CE is a 1/K0 ramp, not a scalar).
- Only `13303-LFQ-1` was opened member-by-member; the other five archives were not
  enumerated. Their settings come from the per-file MaxQuant summary rows.
- `characteristics[strain or breed]` / `[growth condition]` omitted (recommended only;
  no cultivar or growth regime deposited).

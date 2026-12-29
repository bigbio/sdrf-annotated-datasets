# IPX0010016000 (PXD057176)

BLOCKED: the sample-code mapping and the required search parameters are not documented in any
accessible source. No SDRF is provided.

- iProX: IPX0010016000 — https://www.iprox.cn/page/project.html?id=IPX0010016000
- ProteomeXchange: PXD057176 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD057176
- Organism: Mus musculus. Organ: hippocampus. Instrument (PX): timsTOF Pro.
  Acquisition: DIA ("Phos_DIA", 4D label-free). Publication: pending in PX.

## What is known

- 18 Bruker run directories `.d.zip` plus `Phospho_Report.zip` (65.6 MB):
  `Phos_DIA_20230422_{C,X}_{C,D,I}{1,2,3}_...d.zip`.
- PX description: female and male mice, chronic restraint stress, classified as
  anxiodepression-susceptible (AD-Sus) and insusceptible (Insus); hippocampal phosphoproteomes by
  4D label-free quantitative proteomics.
- The paper is "Sex-Specific Hippocampal Phosphoproteomic Features Associated with Stress-Induced
  Phenotypes in Mice Exposed to Chronic..." (Neurochem Res 2026; PMID 42322444,
  doi:10.1007/s11064-026-04819-2). It is **closed access** (no PMC, no open full text).

## Why blocked

1. **The run-code semantics are not published.** `C/X` plausibly encode female/male (Chinese
   雌/雄) and `C/D/I` control / AD-Sus / Insus, but no accessible source states the key; the
   abstract names only AD-Sus and Insus, while the deposit has three phenotype codes.
2. **The paper is closed**, so the Materials and Methods (sample grouping, digestion enzyme,
   modifications, mass tolerances, DIA settings) could not be read.
3. **The required `comment[cleavage agent details]` cannot be verified** and has no "not available"
   sentinel; modifications/tolerances are likewise unavailable.
4. `Phospho_Report.zip` would carry the search parameters, but the 65.6 MB file could not be
   downloaded (the iProX file endpoint timed out).

## Unblock

The paper's Methods, a sample sheet mapping C/X to sex and C/D/I to phenotype (control / AD-Sus /
Insus), and the digestion enzyme plus search parameters, or a readable Phospho_Report.zip. Do not
infer the group key from the letters alone.

# PXD069119 — STILL BLOCKED (2026-12-03 re-screen)

**Status:** author / depositor needed — cannot be recovered from public evidence. Do not re-queue for another public re-screen until a design/SI table defines `Nor` + replicate indices and the `fra_##` crosswalk. This file is the campaign source of truth.

## Checked this pass

- `sdrf-tools fetch PXD069119` → `scratchpad/PXD069119/evidence/` (2026-12-03): **60** vendor RAW + **9** other files (unchanged TMT fraction series `20250603_Super-PELSA_fra_01.raw`–`fra_48.raw` plus FKBP/KPNA2 HDX RAW and PD/HDX sidecars). No MaxQuant `experimentalDesign`, MQ `design` folder, or separate sample-sheet xlsx on PRIDE.
- Deposited PD quant exports (downloaded for inspection):
  - `20250603_Super-PELSA_fra_protein.xlsx` / `fra_peptide.xlsx`: **16** TMT reporter abundance columns, all labeled internal fraction **`F97`** only (no `fra_##` or RAW name crosswalk).
  - Column stubs encode reporter → PD sample group: `130C→Carr`, `126/129N/132N→DMSO`, `127N/129C/132C→MTX`, `128C/131C/134N→Nor`, `128N/131N/133C→Rap`, `127C/130N/133N→Sta` (1 carrier + 5×3 biological groups).
  - `20250603_Super-PELSA_fra_.msf` (~1.7 GB on PRIDE): partial local fetch only; SQLite study tables not readable in this pass.
- Linked publication on PRIDE record: PMC13150797 / Anal Chem 2026 ([doi:10.1021/acs.analchem.5c08021](https://doi.org/10.1021/acs.analchem.5c08021)) — Fisher reanalysis manuscript; cites HOLSER at project level (MTX, staurosporine, rapamycin targets) but does **not** publish a reporter-channel ↔ biological replicate table or supplementary tables defining **Nor**.
- Europe PMC lists supplementary material (`hasSuppl: Y`); ACS/Europe PMC supplementary PDF could not be retrieved here (403).

## Why still blocked

1. **Incomplete file×channel SDRF scope:** PD exports name only aggregate fraction `F97`, not each deposited `Super-PELSA_fra_##.raw`. Without a deposited design/msf confirmation, we cannot tie the 48 LC fractions to the multiplex layout without assuming one global plex (not deposited as an authoritative crosswalk).
2. **Cryptic `Nor` group:** Three channels are tagged `Nor` in PD outputs; neither the linked reanalysis paper nor the PRIDE sample-processing narrative defines what `Nor` means relative to DMSO vehicle, partial-digest control, or reference/empty channel.
3. **Replicate indexing:** Triplets per treatment are distinguishable by reporter ion, but no public artifact assigns biological replicate 1/2/3 within each triplet.
4. **Mixed deposit:** Eleven HDX RAW files (`FKBP3_*`, `KPNA2_*`) are nominally self-describing and separable from the TMT arm, but the campaign blocker for this accession is the **multiplexed HOLSER TMT** set; a partial HDX-only SDRF would still leave the primary 48-fraction TMT deposit unannotated.

No SDRF was written or validated.

## Exact unblock requirement

Authoritative sample/design artifact (deposited SDRF, PD study export, or Methods/SI table) that:

1. Defines **every** TMTpro reporter (126–134N) as biological material + treatment (DMSO, MTX, staurosporine, rapamycin, carrier, and **`Nor`**) + **replicate index**, suitable for HeLa HOLSER partial proteolysis.
2. Confirms the **48** `Super-PELSA_fra_##.raw` files share that single 16-plex layout (or gives per-file maps if not).
3. Optionally documents the FKBP3/KPNA2 HDX RAW files if a single accession-level SDRF is desired.

Until then: do not infer `Nor`, do not number replicates from reporter order alone, and do not open a BigBio PR.
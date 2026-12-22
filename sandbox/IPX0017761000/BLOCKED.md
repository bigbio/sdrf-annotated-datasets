# IPX0017761000 (PXD079806)

BLOCKED: the six runs carry only sample letters (a/b/c) under two acquisition serials
(M25469740/M25469741) and no source maps the serials to the Vehicle versus HDTRA-H groups. No SDRF is
provided.

- iProX: IPX0017761000 — https://www.iprox.cn/page/project.html?id=IPX0017761000
- ProteomeXchange: PXD079806 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD079806
- Organism: Mus musculus (MDA-MB-231 xenograft tumours). Instrument: Orbitrap Astral.
- Publication: Phytomedicine 2026, doi:10.1016/j.phymed.2026.158731 (no PMC).

## What is known

- Six runs `M25469740a_{a,b,c}P1_…`, `M25469741a_{a,b,c}P1_…_DIA_Astral_3.raw.zip`.
- Project description: Vehicle control and HDTRA-H treatment, 3 biological replicates each; DIA-NN
  search; carbamidomethyl fixed, oxidation variable.
- The DIA-NN `report.pg_matrix.tsv` columns are `M25469740a_aP1…cP1` and `M25469741a_aP1…cP1`, with no
  group labels.

## Why blocked

1. **No group → serial map.** Nothing says whether M25469740 or M25469741 is the Vehicle arm.
2. The marker-protein check is not decisive (ITGB1 0.91, MET mixed, glycolysis genes lower in 740 but
   GAPDH/HK2 behave oppositely), so a functional inference would be a guess.

## What would unblock

- A run → group table or the DIA-NN sample sheet naming Vehicle/HDTRA-H.

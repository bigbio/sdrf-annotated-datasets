# IPX0007167000 (PXD045692) — annotation scope

*Vicia faba* root proteins, 18 label-free DDA runs on an Orbitrap Exploris 480, HCD 30 NCE,
templates `ms-proteomics@1.1.0` + `plants@1.1.0`. Every deposited run is claimed exactly once.

## Design

Six groups of three (`I`, `IF`, `IFC`, `M`, `MF`, `MFC`): monocropping (`M`) vs intercropping with
wheat (`I`), crossed with no treatment, *Fusarium oxysporum* f. sp. *fabae* (`F`) and FOF plus acid
(`C`). Both axes vary independently, so the file carries two factors — `growth condition` and
`treatment` — each mirroring its characteristic cell-for-cell.

## Evidence worth knowing

- **Modifications** are proved from the data, not from prose: Carbamidomethyl is fixed by mass
  residual (±0.00005 Da across all 24 cysteine PSMs), Oxidation and Acetyl (`PP=Protein N-term`,
  MaxQuant's own label) are variable, and Deamidation is `TA=N` only because the search token is
  `Deamidation (N)`.
- **Dissociation and energy** come from the raw method (`HCD Collision Energy (%) = 30`,
  `Collision Energy Type = Normalized`, `Fragmentation_HCD`), not from the deposit dropdown.
- **Trypsin `MS:1001251`**, not Trypsin/P: the deposited processing text names trypsin and the
  search output carries no protein-context columns that could support the more specific term.

## Known limitation

The deposit names six runs `FAIMS-IFC1/2/3.raw` and `FAIMS-MFC1/2/3.raw`, while the headers of the
readable copies say `FAIMS-IFS1`/`FAIMS-MFS1` and the deposited `msms.txt` lists `IFS1-3`/`MFS1-3`.
The equivalence is **not proven** — only IFC1 and MFC1 were readable in this pass — so no `IFS` or
`MFS` token appears in any cell: `comment[data file]` and every name follow the deposited file names.
Group membership is unaffected, because it follows the deposited `C` suffix.

The two FAIMS voltages in each method (CV −45 V, −65 V) are identical across every readable run and
carry no experimental contrast, so no ion-mobility column is encoded.

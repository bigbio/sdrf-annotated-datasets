# IPX0013747000 (PXD069432)

BLOCKED: the record gives no digestion enzyme, no acquisition method and no search parameters, and the
deposited search output does not show the succinyl modification. No SDRF is provided.

- iProX: IPX0013747000 — https://www.iprox.cn/page/project.html?id=IPX0013747000
- ProteomeXchange: PXD069432 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD069432
- Organism: Eriocheir sinensis, blood cells. Instrument: timsTOF Pro.
- No publication linked.

## What is known

- Six runs `YAS202411200019-1-{PBS,SE}-{1..3}_…d.raw.zip`, three PBS (healthy) and three SE
  (S. eriocheiris-infected) samples.
- Subproject detail objects: MOD:01819 N6-succinyl-L-lysine, blood cell, blood, E. sinensis.
- Protocol covers anti-Ac-K bead enrichment and LC-MS on a timsTOF Pro but never a digestion step.
- The deposited `Search.raw.zip` holds `db.*`/`lfq.*` CSVs with per-sample areas; the PTM column
  lists only Oxidation (M) and Acetylation (Protein N-term), not succinyl.

## Why blocked

1. **No enzyme.** `comment[cleavage agent details]` is required and the only reserved word is
   'not applicable'; nothing in the record names a protease.
2. **Acquisition unclear.** The timsTOF files may be DDA-PASEF or diaPASEF; neither the protocol nor
   the PX XML states it.
3. **Modification inconsistent.** The study is titled a succinylation proteome and PX lists
   MOD:01819, yet the deposited search output's PTM column shows acetylation/oxidation only, so the
   search configuration cannot be inferred.

## What would unblock

- The digestion enzyme, the PASEF scheme, and the search parameter file (or an output carrying the
  succinyl modification).

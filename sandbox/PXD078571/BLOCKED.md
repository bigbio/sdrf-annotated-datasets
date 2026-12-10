# BLOCKED: PXD078571 — sandbox draft, do not promote yet

This folder holds work-in-progress SDRFs for PXD078571 (iProX IPX0017203000). They pass
`parse_sdrf validate-sdrf`, `sdrf-tools structure`, `sdrf-tools check` and `sdrf-tools score`,
but some values cannot be verified from an accessible primary source. They are parked under
`sandbox/` and must not be promoted to `datasets/` until the items below are confirmed.

## Files

| file | content | shape |
|---|---|---|
| `PXD078571-dda.sdrf.tsv` | DDA spectral library, 6 fractions x 2 runs | 12 rows x 29 columns |
| `PXD078571-dia.sdrf.tsv` | DIA time course, 5 time points x 3 runs | 15 rows x 31 columns |

Total: 27 raw runs. The two deposited DIA-NN outputs (`cmds.txt`, `report.gg_matrix.tsv`) are not
runs and are not annotated.

## Verified from the accessible record / run names

- *Mus musculus*, neuronal cells; Orbitrap Exploris 480 (MS:1003028).
- Acquisition split: 12 DDA runs (`480_XHN_DDA_Fr1..6_RP01/02.raw`) and 15 DIA runs
  (`480_XHN_DIA_RB_{Control,10min,30min,1h,3h}_RP01..03.raw`).
- DIA time points: 10 min, 30 min, 60 min (1h), 180 min (3h); `Control` is the untreated/time-zero arm.
- DDA: 6 fractions, 2 runs per fraction; DIA: single injection per sample.
- Every `comment[data file]` matches a deposited raw name verbatim; no missing/invented files.

## Provisional — needs confirmation before promotion

1. **Digest enzyme `Trypsin`**: not stated in the deposit (no sample-processing protocol), the
   publication is pending, and `download.iprox.org/.../cmds.txt` is unreachable, so the DIA-NN
   search parameters could not be read. `sdrf-tools reconcile` reports
   `cleavage_agent_unsupported`. Trypsin is carried from the prior local annotation.
2. **Replicate semantics**: `RP01..` are annotated as technical replicates (biological replicate
   1). The deposit never says whether they are technical or biological; if they are biological
   replicates, the `biological`/`technical` replicate columns must be swapped.
3. **`Control` -> `0 min`**: the DIA control arm is encoded as 0 min. The run name says only
   `Control`; the time-zero mapping is an inference.
4. **Label-free**: no chemical/metabolic labelling is described; label-free is carried from the
   prior annotation.
5. **Not stated anywhere accessible**: organism part (neurons; brain vs culture not specified),
   mouse strain, sex, search modifications, dissociation method, precursor/fragment tolerances.
   Organism part/strain are `not available`; disease/developmental stage are `not applicable`;
   modifications/dissociation/tolerances are `not available`.

## Why it is blocked

The publication is pending (ProteomeXchange MS:1002858; no Europe PMC record), the iProX sample
sheet requires login, and `download.iprox.org` is unreachable from the annotating host, so the
deposited DIA-NN `cmds.txt` / `report.gg_matrix.tsv` could not be read. No accessible primary
source resolves items 1-5.

## Independent review verdicts

Both SDRFs were reviewed in fresh, isolated contexts:

- `PXD078571-dda.sdrf.tsv` — **FAIL**: 2 important findings (Trypsin unsupported; biological
  vs technical replication unverified); no blocker.
- `PXD078571-dia.sdrf.tsv` — **FAIL**: 3 important findings (Trypsin unsupported; replication
  unverified; `Control` -> `0 min` inference); no blocker.

Both reviewers confirmed spec compliance, ontology integrity, file mapping and deterministic
validation pass (score 95/100 DDA, 100/100 DIA).

## What would unblock

- The paper's Methods (digest enzyme, search modifications, activation, sample preparation), or
- the deposited DIA-NN `cmds.txt` / `report.gg_matrix.tsv`, or the iProX sample sheet (replicate
  type, treatment/control definition, cell source).

Once confirmed: correct the values, re-run validation and a fresh independent review, then
promote the folder to `datasets/` with `git mv`.

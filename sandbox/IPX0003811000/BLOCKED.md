# BLOCKED: PXD032128 / IPX0003811000 — sandbox draft, do not promote yet

Work-in-progress SDRF for PXD032128 (iProX IPX0003811000): hierarchical helical carbon nanotube
fibre as an ACL replacement, rabbit implant model. It passes `parse_sdrf validate-sdrf`
(warnings only), `structure`, `check` and `score` 100/100, but the publication is closed and
several values cannot be verified.

## File

`IPX0003811000.sdrf.tsv` — 80 rows x 33 columns.

## Verified from the accessible record / run names

- Rabbit anterior cruciate ligament implant model (title/abstract).
- Q Exactive HF-X (ProteomeXchange).
- Material groups and time points from the run names: HHF, PET fiber, Carbon fiber, PET plate,
  Carbon plate, electrospinning PET; Hour 6 / Day 1 / Day 3 / Day 5; rep 1-5.
- The 20 `21P1195_1..20` runs are one sample (prior annotation: one source, biological replicate 1;
  the deposit aggregates them in `21P1195_all.mgf`), annotated as fractions 1-20.
- Every `comment[data file]` matches a deposited raw name verbatim (80/80).

## Important / open items

1. The publication (Nat Nanotechnol 2023, PMID 37142709, DOI 10.1038/s41565-023-01394-3) is closed
   (no PMC/OA copy); no Methods or search parameters are accessible.
2. `Trypsin`, `Data-dependent acquisition`, `label-free` and `HCD` are provisional (prior
   annotation); the deposit itself states none of them.
3. The ProteomeXchange species list includes both *Homo sapiens* (9606) and *Oryctolagus cuniculus*
   (9986) with no per-run species map; all runs are annotated as rabbit, which the reviewer flags.
4. The 21P1195 sample's organism part/treatment ("anterior cruciate ligament" / "bone tissue") comes
   only from the prior annotation.
5. Search modifications and mass tolerances are `not available` / `not applicable`.
6. The supplied validation log predates the final rebuild; it should be regenerated hash-bound.

## Independent review

Two fresh isolated reviews both **FAIL** (the second: no blocker, 5 important findings: provisional
digest/acquisition/label/HCD, unresolved human/rabbit species, 21P1195 organism-part/treatment,
stale validation log). Spec, ontology, file mapping and deterministic validation passed.

## What would unblock

The paper Methods / supplementary, the iProX sample sheet (per-run species, material, time, 21P1195
role) or the search/settings files. Then correct the values, re-validate, dispatch fresh reviews and
`git mv` the folder to `datasets/IPX0003811000/`.

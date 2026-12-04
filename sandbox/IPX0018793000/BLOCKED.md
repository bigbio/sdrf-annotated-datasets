# IPX0018793000 (PXD082112) — BLOCKED

- iProX: IPX0018793000 — https://www.iprox.cn/page/project.html?id=IPX0018793000
- ProteomeXchange: PXD082112 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD082112

## Status

**BLOCKED — no SDRF generated.** The deposited search output names six samples that do not match the
eight deposited runs.

## Dataset

Biomimetic hydrogel reversing liver fibrosis (mouse). Subproject IPX0018793001 holds 8 RAW runs
(`A1`, `A2`, `A3`, `B1`, `B2`, `B3`, `D1`, `E1`), two `.mzML` files (`D1`, `E1`) and two PD tables.

## Why it is blocked

1. **Search output and runs disagree.** `Groups.xls` carries six samples named `Pg_1` … `Pg_6`, while
   the deposit has eight runs named A1-A3, B1-B3, D1, E1. Nothing maps `Pg_1..6` to those runs, so the
   group structure (A, B, D, E — presumably several hydrogel/dose arms) cannot be recovered.
2. **The design is unbalanced and unexplained.** A and B have three runs each, D and E one each, and
   the extra `.mzML` files for D and E suggest re-exports; without a sample sheet neither the replicate
   count nor the arm identity can be asserted.
3. **No publication.** PROXI records the dataset as publication pending, so the Methods cannot fill
   the gap.

## What would unblock it

A sample sheet mapping `Pg_1..6` (or each run A1/B1/D1/E1) to its treatment arm and replicate, and a
statement of whether D1/E1 `.mzML` duplicate their `.raw`.

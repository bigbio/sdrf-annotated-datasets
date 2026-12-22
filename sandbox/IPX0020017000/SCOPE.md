# IPX0020017000 (PXD085296 / IPX0020017001) — scope of the annotation

Annotated: 10 rows × 44 columns, ms-proteomics+human+dia-acquisition+cell-lines @1.1.0.
This note is the shipped decision record for the annotation; the working report and evidence
manifest are local review artifacts and are not part of this repository.

## Scope decisions that matter to a reviewer

1. **The archive, not the search output, defines the row set.** `20251225.rar` was fully
   enumerated by walking its RAR5 headers over HTTP Range (231 members, ends at the `QO` block).
   It holds 10 runs: `ZJY-C2_15571`, `C3_15573`, `C4_15575`, `B2_15595`, `B3_15597`, `B4_15599`,
   `F1_15606`, `F2_15608`, `F3_15610`, `F4_15612`.
2. **The deposited `.sne` searched different runs.** Its head lists project `ZJY-V20.3` and 20
   files numbered 15680–15721 (`B2-1…J6`), none of which is in the archive (the archive's `F2` is
   15608; the `.sne`'s `F2` is 15713). No setting from the search output was transferred.
3. **DIA ladder measured per run.** `diaSettings.diasqlite` in each `.d`: 24 windows, centres
   412.5–987.5, width 25.0, 1/K0 0.64–1.37 → outer edges **400 / 1000**, identity
   `next = mz + (w_i+w_next)/2` exact on 23/23 boundaries. All 10 `.d` carry a byte-identical
   table.
4. **Modifications are `not available`**, not invented: `ModificationList` = `MS:1002864`,
   protocol says only "reduced, alkylated", and the `.sne` is an unreadable proprietary container.
   Same for both tolerances and the reduction/alkylation reagents.
5. **No factor value**: `B*/C*/F*` codes have no deposited meaning (letters are not a map), so
   `characteristics[treatment]` is `not available` and no `factor value[...]` column exists
   (expected `no_factor_value` advisory).
6. **Instrument** `MS:1003230 timsTOF Pro 2` (method `<configuration>` token `timsTOF_Pro_2` +
   prose), not the XML dropdown's `MS:1003005 timsTOF Pro`.
7. **Dissociation** `MS:1000422` beam-type CID — timsTOF collision cell, ontology first; the
   common timsTOF default `MS:1000133` was deliberately not copied.

## Unread

* `SampleInfo.xml` (4,926 B in every `.d`): the archive is solid, so a member only decompresses
  from its block start; the last member of a 1.3–2.6 GB `.d` was out of reach.
* The 1.4 GB `.sne` body (settings/results): only its 4 KB head is textual.
* `analysis.tdf`/`analysis.tdf_bin` of every run (5.5 MB / 0.8–2.6 GB compressed).

## Host

`download.iprox.cn` only. It died at 14:21 and returned at 14:56 (2026-12-16); the walk and the
per-run window extraction completed after it returned.

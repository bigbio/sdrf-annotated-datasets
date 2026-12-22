# IPX0012493000 annotation scope

One SDRF, one subproject, one acquisition mode:

- `IPX0012493000.sdrf.tsv` — 36 rows × 35 columns, the **36 deposited Bruker `.d.zip`**
  runs of subproject `IPX0012493001`, validated against `ms-proteomics@1.1.0` +
  `dia-acquisition@1.1.0`. Everything in the deposit is one diaPASEF (DIA) experiment, so
  there is no DDA arm and no split.

## The replicate axes (corrected after review)

Run names read `<date>_ZY_<1|2>-<code>-<1|2|3>_<slot>_<id>`. The trailing index is the
**biological replicate**, `ZY_1`/`ZY_2` is a **growth-phase** axis, and each run is one sample:
`characteristics[biological replicate]` = 1/2/3, `comment[technical replicate]` = 1,
`source name` = the run stem (36 unique), and `characteristics[treatment]` /
`factor value[treatment]` = `logarithmic phase` (`ZY_1`) or `stationary phase` (`ZY_2`).
That mapping is the paper's own source data, not naming convention: the supplementary
DIA-NN sheet (MOESM8, "Supplementary Fig. 3", "…across distinct growth phases … n = 3
biological replicates") reproduces run-for-run — `25040819` OxyC is 19,278/21,843/19,344 in
all three `ZY_1` OT runs and blank in all three `ZY_2` OT runs, and the `25040815` 022
OxyA/OxyB/OxyD orderings 2>1>3 and 3>2>1 match its 18.229/18.435/17.970 and
18.314/18.682/18.958, with OxyA/B/D blank in every 0J and OT run. An earlier draft had these
inverted (phase as replicate 1/2, replicates as technical 1/2/3).

Study: 梁锦程 / Zou Yang, Liu Tiangang lab (Wuhan University) —
"Development of a versatile chassis for the efficient production of diverse type II
polyketides", Nat Commun 2025, `doi:10.1038/s41467-025-62659-0` (PMC12334735). The paper's
Data Availability names `IPX0012493001` as the deposit for the targeted protein analysis.
PRIDE `PXD065819` returns 404 — this is an iProX-only deposit with no PRIDE mirror.

## Templates and why

- `ms-proteomics@1.1.0` — LC-MS/MS proteomics, the required technology layer.
- `dia-acquisition@1.1.0` — acquisition is DIA (diaPASEF); this layer contributes
  `comment[scan window lower limit]` / `[scan window upper limit]` / `[isolation window width]`.
- **No organism layer.** The samples are three *Streptomyces*/*Kitasatospora* bacteria, and
  the spec's organism layers are exactly `human`, `vertebrates`, `invertebrates`, `plants`,
  `metaproteomics`. A pure-culture actinomycete is none of them: `metaproteomics` is defined
  as microbial-**community** proteomics and it `excludes: sample-metadata`, i.e. it would
  strip `characteristics[organism]`. `ms-proteomics@1.1.0` is `usable_alone: true`, and 902
  sampled bacterial datasets in this repo (E. coli, Bacillus, Streptomyces) declare
  `ms-proteomics` alone — including this campaign's own `IPX0001928000` (E. coli). The
  species are carried in `characteristics[organism]`.

## The six deposited run codes

No sample sheet exists anywhere in the deposit (the PX XML has no `SampleList`; the
`SampleInfo.xml` inside each raw carries only the run name). The codes were resolved from
deposited evidence:

| code | organism | deposited evidence |
|---|---|---|
| `0J` | *Streptomyces albus* J1074 | batch-25040815 search DB holds only `_STRA4`+`_KITAU`; its 0J runs are STRA4-dominant (59–61 % of summed intensity) |
| `OT` | *Streptomyces lividans* TK24 | batch-25040819 search DB holds only `_STRLI`+`_KITAU`; its OT runs are STRLI-dominant |
| `022` | *Kitasatospora aureofaciens* | KITAU-dominant (93–99 %) in all three searches |
| `01`, `02`, `03` | *Kitasatospora aureofaciens* | KITAU-only DB, 98–99 % KITAU |

The PX XML `SpeciesList` names exactly those three organisms, and the paper's three OTC
expression hosts are `J1074_otc`, `TK24_otc`, `J1-022_otc`.

**Limitation:** within *K. aureofaciens* the deposit distinguishes four codes (022, 01, 02,
03) while the paper describes `J1-022_otc` plus three engineered chassis
(`Chassis1.0_otc`, `Chassis1.1_otc`, `Chassis2.0_otc`) for the same comparison. No deposited
artifact maps 01/02/03 onto those names, so **no chassis-level claim is made**: the four
codes are carried in `source name` and share one `factor value[organism]` level. Do not
"repair" this by guessing an order.

## DIA windows (measured, not nominal)

`comment[scan window lower limit]` = **450.029319**, `[scan window upper limit]` =
**1010.029319**, `[isolation window width]` = **7.0**, decoded from the deposited
`diaSettings.diasqlite` (`DiaWindowsSpecification`, 80 windows of `Type=1`) inside each
`.d.zip`, read over HTTP Range. Lowest centre 453.529319 − 3.5, highest centre 1006.529319
+ 3.5. The 80 windows have 80 distinct centres whose sorted consecutive spacing is exactly
7.0 m/z (`IsolationOverlap` 0), so the union tiles the envelope contiguously. Three batches
were decoded and are byte-identical; the value is applied to all 36 rows as a method-level
property (the MS method name is the same `diaPASEF_LC20-30min_7Da_50ms_1.05sec`).

The paper's "MS1 and MS2 scans covered 100–1700 m/z" is the **scan range** and is
deliberately NOT the window limit.

## Not annotated / not claimed

- `comment[dissociation method]` = `NT=beam-type collision-induced dissociation;AC=MS:1000422` on
  all 36 rows. The raw's own method carries no activation-type field (generic
  `MSMSManual_ListFragmentationMode` entries only), so nothing there names it — but a diaPASEF
  collision cell is definitionally beam-type, `MS:1000133` is *resonant* CID and cannot apply, and
  the campaign settled timsTOF PASEF as `MS:1000422` (RUN_STATE §2). Sibling IPX0014854000 asserts
  it on the identical acquisition cell.
- Ion-mobility bounds: the diaPASEF table says 0.85–1.24386 1/K0 while the prose says
  0.6–1.6 Vs/cm². The two disagree, so no `comment[ms min im]`/`[ms max im]`.
- The six `*_report.{pg,pr}_matrix.tsv` files are SEARCH outputs, not `comment[data file]`.
- The `.xml` deposit entry is the PX record, not a data file.

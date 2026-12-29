# IPX0003199000 - SDRF sandbox draft

**Project:** "N-terminomic Analysis of Mycobacterium tuberculosis H37Rv" (iProX
IPX0003199000 / subproject IPX0003199001; ProteomeXchange PXD026846 used internally).
Organism *Mycobacterium tuberculosis* H37Rv (NCBI TaxID 83332), LTQ Orbitrap Velos,
TMPP N-terminal labelling, bottom-up LC-MS/MS.

## Why this stays in sandbox (unresolved biological-replicate mapping)

This is an **explicitly unresolved draft**. It is held in `sandbox/` rather than
`datasets/` because the biological-replicate / fraction mapping for the 13 RAW
acquisitions **cannot be resolved from the deposit or the paper**.

The study Methods report **three biological replicates** and a fractionation series
(3 in-gel gel pieces × 4 StageTip sub-fractions = "total 12 samples" per the Methods),
but the deposit holds **13 RAW acquisitions** with **no acquisition→(replicate, gel
piece, sub-fraction) mapping table**:

```
TMPP_1_1.raw
TMPP_1_1_2.raw
TMPP_1-2.raw
TMPP_1-3.raw
TMPP_1-4.raw
TMPP_2_1.raw
TMPP_2-2.raw
TMPP_2-3.raw
TMPP_2-4.raw
TMPP_3-1-2.raw
TMPP_3-2.raw
TMPP_3-3.raw
TMPP_3-4.raw
```

The filename prefixes (`TMPP_1*` / `TMPP_2*` / `TMPP_3*`, of 5 / 4 / 4 files) are
**consistent with** three biological replicates but do **not** establish that scheme:
the same numbering could arise from three gel pieces or three injection series, the
group sizes are not even, and 13 files match neither a single "12 samples" series nor a
replicated 12-fraction series. The deposit supplies no per-file assignment (no sample
sheet; `Raw.zip`/`Result.zip` carry no mapping), and the paper (Shi J et al.,
*Genomics* 2022;114(1):292–304, doi:10.1016/j.ygeno.2021.12.001) is subscription-only
with no per-file replicate table in the accessible Methods. pFind results were not
resolvable to per-replicate fractions from the deposited archive metadata.

Per the SDRF review guidance, the three biological replicates must **not** be inferred
from filename prefixes alone, and an unknown mapping must not be encoded as a single
shared sample with 13 distinct fractions (which would collapse biological replication
and treat repeat injections as independent fractions). Therefore the draft is retained
here as unresolved rather than published as a fabricated hierarchy under `datasets/`.

## What the accompanying SDRF encodes

`IPX0003199000.sdrf.tsv`: 13 rows, one per deposited RAW acquisition. It uses the
`ms-proteomics` v1.1.0 template with a single source (`MTB_H37Rv_TMPP_Nterm`,
biological replicate 1) and per-row `comment[fraction identifier]` 1–13. This
single-parent encoding is **not** a claim about the true replicate structure; it is
the only representation that does not invent a mapping that the deposit does not give.

## What would unblock promotion to `datasets/`

An authoritative acquisition→(biological replicate, gel piece, sub-fraction) mapping,
from the study authors or an equivalent source (e.g. a deposited sample sheet or pFind
result naming the replicate for each RAW file). With that, the three biological
replicates should be encoded as three source rows with
`characteristics[biological replicate]` 1–3 and fractions renumbered within each;
nothing else in the file needs to change. The mapping is unresolved; do not infer it
from filename prefixes.

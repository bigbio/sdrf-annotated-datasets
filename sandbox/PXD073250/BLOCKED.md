# PXD073250 — BLOCKED

`PXD073250` is held in `sandbox/PXD073250/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

**Blocker: the `pop1`/`pop2` → FACS population key does not exist.**

| | |
|---|---|
| Screen label | `include` (correct — FACS-sorted single cells from CCS skin tumor) |
| Publication | PMID:42373542 / doi:10.26508/lsa.202603759 (gold OA, CC-BY, full text read) |
| Deposited | 549 raw `.d.zip` (529 single cells + 20 blanks) + 8 result/FASTA/library files |
| Structure | 6 plates × 2 populations; `plate`+`well` uniquely identifies each cell |

The study sorts **two** populations (paper, Methods):
- `CD45−/CD200+` — tumor keratinocyte population
- `CD45+/CD74+` — immune cell population

Every single-cell filename carries `singlecell_pop1` or `singlecell_pop2`. **The string "pop"
does not appear anywhere in the paper**, and no source maps `pop1`/`pop2` onto the two antibody
phenotypes. Per-cell type (macrophage / dendritic cell / keratinocyte) is *analysis-derived*
(Seurat clustering + FACS cross-reference), not deposited per run.

The mapping is *inferable but not stated*. Deposited `report.pg_matrix.tsv` protein counts:

| group | n | mean | median |
|---|---|---|---|
| pop1 | 263 | 476 | 349 |
| pop2 | 266 | 787 | 709 |
| blanks | 28 | 39 | 0 |

versus the paper (Fig 2C, over the 419 QC-passed cells): `CD45−/CD200+` mean **467**,
`CD45+/CD74+` mean **914**. The ordering matches unambiguously (pop1 < pop2), implying
pop1 = `CD45−/CD200+` and pop2 = `CD45+/CD74+`.

**This was deliberately NOT used.** It is inference from data, not deposited metadata, and it
would silently assert cell identity for 529 rows on the strength of a summary-statistic
comparison. The paper's values are QC-filtered while the deposited set is not, so the exact
values do not correspond; only the ordering does.

**Unblocked by:** a `pop1`/`pop2` key from the authors, or deposition of the per-cell FACS index
data (the paper states cell annotations were validated "by cross referencing with each cell's
FACS markers", so per-cell marker values exist but were not deposited).

**Also inaccessible:** Table S1 (patient demographics — needed for `characteristics[age]` /
`[sex]`, both `required` in the `human` template) is in supplementary material behind the
publisher; `life-science-alliance.org` returns HTTP 403 to programmatic fetch.

**Worth noting for tooling:** PRIDE and Europe PMC both report `is_open_access: false` for this
paper. It is in fact **gold OA, CC-BY**, and Unpaywall resolved the publisher PDF immediately.
Trusting the OA flag would have skipped the Methods entirely.

---

## Files

- `sandbox/PXD073250/BLOCKED.md` — this note
- `sandbox/PXD073250/PXD073250.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD073250/PXD073250.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD073250/PXD073250.provenance.json` — local draft artifact, preserved for reference only

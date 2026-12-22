# IPX0008353000 / PXD050570 — annotation scope (1 of 3 subprojects)

**What this annotation covers:** subproject **IPX0008353006** only — the IP-MS arm, six
Thermo `.raw` files, `IPX0008353000.sdrf.tsv` (6 rows × 30 columns).

**What it does NOT cover:** subproject **IPX0008353004** (ubiquitinome) and
**IPX0008353005** (proteome), which together hold **12 of the deposit's 18 vendor raws**
(Bruker `.d`). They are deliberately unannotated, not lost.

## Why those two are out of scope

Their only deposited search evidence is exported result workbooks (`proteinGroups.xlsx`,
`GlyGly (K)Sites.xlsx`, `modificationSpecificPeptides.xlsx` for IPX0008353004; `Peptide
groups.xlsx`, `Protein quantitation.xlsx` for IPX0008353005), and neither subproject's ZIP
contains a search-parameter file — no `mqpar.xml`, no `parameters.txt`, no `report.log`, no
`.sne` and no DIA-NN output — so the digest and the modification set these two searches used
are unrecorded. `comment[cleavage agent details]` is a column the ms-proteomics template
forbids sentinelling (`allow_not_available: false`, as it also does for `comment[instrument]`,
`comment[label]` and `comment[fraction identifier]`), so with no digest source there is no
legal value and the file cannot be built without inventing one. The paper is closed access and
the figshare supplement has no MS section, so no external source supplies the digest either.

This is the same rule that blocks a dataset outright when no enzyme exists anywhere — here it
applies per subproject, because the IP-MS arm *does* deposit a PEAKS Studio 8.5 `.mzid` naming
`<Enzyme missedCleavages=2>` with `SiteRegexp (?<=[KR])(?!P)`, which is what the six annotated
rows use.

## Unblock

Any deposited search-parameter file, `mqpar.xml`, DIA-NN/Spectronaut log, or a manuscript
methods statement declaring the protease for IPX0008353004 / IPX0008353005. The Bruker `.d`
raws themselves are present and readable.

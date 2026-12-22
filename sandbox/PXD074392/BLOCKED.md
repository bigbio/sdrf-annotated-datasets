# PXD074392 BLOCKED (provisional, sources unreachable)

Study: Comparative Cell Cycle Phosphoproteomics (Mol Cell Proteomics 2026, DOI 10.1016/j.mcpro.2026.101687, PMID 42914054). Triplex dimethyl L/M/H, 5 cell lines, 190 RAW.

## Why
No stated L/M/H -> interphase/mitosis/cytokinesis map could be obtained. Nothing was annotated or guessed.

## Evidence checked (this attempt)
- Europe PMC search record: no PMCID, isOpenAccess=N, abstract only (cytokinesis varies more than mitosis across cell types); Methods not retrievable.
- PRIDE FTP directory and CAKI_phospho_mqpar.xml (direct FTP): upstream connect timeout/remote connection failure, two attempts a minute apart.
- PRIDE file viewer for CAKI_phospho_mqpar.xml: "Failed to fetch".
- Second Europe PMC call: rate limited. Earlier-known: submitter DDA_experimental_design.sdrf.tsv has no channel->stage map.
- This is a tooling outage, not proof the map is absent: mqpar labels/group names were NOT read.

## What would unblock
- Read *_mqpar.xml (labels, group/experiment names) and the paper Methods/figure legends (full text via publisher or PMC when available) stating which label is interphase/mitosis/cytokinesis, and whether it is constant across cell lines and runs.
- Raw-name -> cell line/fraction/replicate parts from files/all (not re-derived here).

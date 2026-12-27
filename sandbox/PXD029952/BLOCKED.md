# PXD029952: not ready for datasets/

The text below is the annotating agent's report.

# PXD029952 - BLOCKED (no SDRF built)

Study: Wörtz et al., Front Microbiol 2022, doi:10.3389/fmicb.2022.822304 (PMC9051519). The MS part is an anti-FLAG pull-down of FLAG-Cas1 from Haloferax volcanii (delta-cas1 background): one FLAG control purification and two FLAG-Cas1 purifications, gel-filtration fraction, SDS-PAGE, DDA on an Exploris.

## Why
- The 29 raw files cannot be mapped to the purifications. They fall into 19 "L1_1..19" runs, 9 "Band_1..9" runs and one "Fr_ISD_5" run. The deposited MaxQuant outputs group them as experiment L1 (19 files) and band1..band9 (9 files). Nothing in the paper, PRIDE record, MaxQuant parameters or file names says which files belong to the FLAG control, to purification 1 or to purification 2, or what the 19 L1 runs and 9 bands are (gel slices of which purification, which fractions).
- Paper Table 3 peptide counts (e.g. UvrA 73, Cas1 46) match the L1 experiment proteinGroups (all 19 files pooled), so that table is a pooled result and does not give a per-run map.
- Fen1 (5 peptides in the paper) also matches the pooled L1 output. The FLAG-only control is not identifiable in the deposit.
- No source gives n per group or independent preparations beyond "one control and two FLAG-Cas1 purifications"; run suffixes would not establish replicates.

## Sources tried
PRIDE record and files; Frontiers full text (Europe PMC fullTextXML returned HTTP 500; PMC page served a robot challenge); MaxQuant summary/parameters/proteinGroups in L1.zip and single_1to9.zip; the Scaffold .sf3 file (file table has no sample names beyond internal spectrum names); Supplementary Tables 1-6 not obtained (links are on the Frontiers page, not fetched; no table of run names expected there).

## Unblock
A run list from the authors (which raw files are FLAG control, FLAG-Cas1 purification 1 and 2, band and fraction numbers).

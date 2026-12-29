# PXD005681 - blocked: mouse-to-condition map not available

Study: Brandt et al., Cell 2018 (PMID 30445039, PMC6541012, doi:10.1016/j.cell.2018.10.015). Mouse liver
SILAC (Lys6 spike-in) phosphoproteome of male C57BL/6N mice: fasted, 30 min refed, or 30 min caged food,
five biological replicates each.

## What is established
- The deposit holds 246 `.raw` files and `SEARCH.zip` (MaxQuant 1.5.3.8 output).
- `SEARCH.zip/experimentalDesignTemplate.txt` maps every raw file to a fraction (1-12) and to one of
  17 MaxQuant experiments: `Liver_06_01`, `07_01`, `08_01`, `09_01`, `09_02`, `10_01`, `11_01`, `12_01`,
  `13_01`, `14_01`, `15_01`, `23_01`, `26_01`, `27_01`, `28_01`, `29_01`, `30_01`.

## What is missing
- Which experiment is fasted, refed or caged food. No deposited file (record, design template,
  `summary.txt`, `parameters.txt`, column headers of the phosphosite table) and no passage of the paper says so.
- The 17 experiments carry 16 distinct numbers, while the paper reports 15 mice. The extra entries
  (for example `09_01` and `09_02`) are not explained.

The number ranges were not used to guess the groups.

## Sources tried
- PRIDE project record and full file list.
- Author manuscript full text (PMC open-data bucket `PMC6541012.1`; it holds only the article text and XML).
- Europe PMC supplementaryFiles: refused, "Article with id PMC6541012 is not open access one".
- Supplementary Table S2 (identified phosphosites) on `ars.els-cdn.com` and the PMC website: both hosts are
  refused by the network policy of the annotation session.

## What would unblock it
- Supplementary Table S2 (`mmc2.xlsx`) or the supplemental figures (Figure S2), if they label the
  ratio columns by condition; or
- a statement from the authors giving the condition of each `Liver_NN_MM` experiment.

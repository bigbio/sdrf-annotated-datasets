# PXD075864 - blocked: deposited files do not belong to the described study

PRIDE describes a mouse liver study: membrane progesterone receptor agonist OD02-0 versus vehicle in
diet-induced obese mice, total proteome and phosphoproteome, Q Exactive HF (Nader et al., FEBS J. 2026,
PMID 43145896, doi:10.1111/febs.70813).

The 38 public files of the accession hold none of that data:

- 36 run files: 18 `.raw` and 18 `.d.zip`, all named `Stim_{WT,PoK}_{Oocyte,Eggs,OT_Ion}_{1,2,3}`.
- `P133_Nancy_Oocyte_IP_report.tsv` (Spectronaut report): timsTOF HT runs from
  `P133_Nancy_Oocytes_Phospho_..._Dec_2025`, searched against `xlaevisProtein_with_Human_mCherry_STIM1`
  (Xenopus laevis), with conditions such as `Pok_Eggs`.
- `P133_Nancy_Oocyte_IP_Phospho.tsv.xlsx`: the companion result table.
- A header of `Stim_WT_Eggs_1.raw` names an Orbitrap Exploris 480, not the Q Exactive HF of the record.

This looks like a file set of another project (Xenopus oocyte/egg STIM1 phosphoproteomics) uploaded under
this accession. No SDRF is proposed: annotating it from the record would be false, and the files that are
there are not liver or liver-disease data.

## Sources tried
- PRIDE project record and full file list; head of the Spectronaut report; directory of one `.d.zip`;
  header strings of one `.raw`.
- Publication: abstract only (no open full text in Europe PMC).

## What would unblock it
The submitters (contact on the PRIDE record) replacing or adding the mouse liver raw files.

# PXD035818: not accepted yet (PXD035818-msms failed its second review)

PXD035818-item-two passed its second independent review. PXD035818-msms did not, after the one repair pass allowed, so the whole dataset stays in sandbox.

## Open findings on PXD035818-msms.sdrf.tsv

1. Rows peptide_000 and peptide_103 give precursor and fragment tolerance as `not available`, but deposited searches cover their spectra:
   `01082022_PEP00_2.0100060.dta` (search F416963) matches `031220_PEP11_2.raw`, and `01082022_PEP103_2.0100131.dta` (search F416964) matches `18122020_PEP104_2.raw`.
2. Row peptide_103 records fixed phosphorylation on T and on Y; search F416964 used both as variable (and phospho on S,T).

## What would unblock it

- Set precursor tolerance to 1.2 Da and fragment tolerance to 0.6 Da on the two rows, and remove the related limitation from the evidence manifest.
- On peptide_103 use `NT=Phospho;AC=UNIMOD:21;TA=S,T;MT=Variable` and `NT=Phospho;AC=UNIMOD:21;TA=Y;MT=Variable`.
- Update the evidence claims and digest, then obtain a new independent review and move both files to `datasets/`.

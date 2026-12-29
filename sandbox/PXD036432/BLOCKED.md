# PXD036432 urine (DDA) SDRF: not ready for datasets/

The kidney tissue (DIA) SDRF of this project passed review and is proposed in `datasets/PXD036432/`.
The urine SDRF here failed two independent review rounds, so it stays in the sandbox.

## Open finding (last round)
- `characteristics[biological replicate]` is a running index of the kidney numbers in the file names. Together with the
  tissue runs it asserts 9 biological units (urine from 7 kidneys), while the paper reports 8 kidneys with the urine of
  4 patients excluded. Tissue runs name kidneys 4, 6 and 9-14; urine runs name 4, 7, 9, 11 (T30-T120) and 4, 12, 13, 14 (T0).

## Minor, evidence manifest
- The precursor tolerance claim names `mainSearchPeptideTolerance`; the `mqpar.xml` element is `mainSearchTol`.
- Run 279 used a different method file than run 275; the technical replicate claim does not say so.

## What would unblock it
Drop the biological replicate column and record the count contradiction as an unresolved conflict, then review again.
A statement from the submitters on which urine sample belongs to which kidney would settle the identities.

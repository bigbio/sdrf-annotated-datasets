# PXD022132 (JPST000988): BLOCKED, specimen-to-run mapping unknown

- ProteomeXchange: PXD022132 (https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD022132)
- Publication: https://doi.org/10.1016/j.abb.2020.108653
- Organism: Mus musculus (ileum). Instrument: Q Exactive. Label free, 6 RAW files.

## Status

**BLOCKED. The draft SDRF here is not analysis-ready.**

The draft gives the six runs six different `source name` values
(`unresolved-Mouse-intestine-20` to `-25`) and has no
`characteristics[biological replicate]` column. SDRF-Proteomics 2.0.0 reads that
as **six distinct biological samples**. No public source supports this. The
`unresolved-` prefix does not change how tools read it.

## Why it is blocked

No source checked gives an animal count or says which specimen each run came
from: publication, Nagoya University thesis documents, supplementary figures and
Table S1, jPOST XML, Byonic result workbook, RAW file headers.

- Acquisition names end in `Mouse-intestine-20` to `-25`. Sample ID and vial are
  `1` in all six RAW headers.
- The publication says IP-HILIC fractions 18 to 25 were mixed before LC-MS/MS.
  The numbers 20 to 25 fall inside that range, so the runs could also be separate
  fractions.
- Methods describe untreated and LPS-treated mice without saying which entered
  these runs.

Aliquots of one preparation, a pooled lysate, separate preparations and separate
fractions all remain possible. A shared `source name` or technical replicate
numbers would be just as unsupported as six distinct samples.

## What would unblock it

An answer from the authors, or the original acquisition worksheet, stating for
each of the six RAW files:

1. which animal or pool it came from, and how many animals were in each pool;
2. whether the runs are repeat injections, separate preparations or separate
   IP-HILIC fractions;
3. whether the animals were untreated or LPS-treated, and their sex.

## Promoting

Fix `source name`, the replicate columns and `comment[fraction identifier]` from
that answer, rebuild and re-review, then move the folder back to
`datasets/PXD022132/`. The evidence manifest and provenance record still name the
`datasets/` path and describe the draft as it was submitted.

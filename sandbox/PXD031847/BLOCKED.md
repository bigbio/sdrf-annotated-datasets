# PXD031847: held (second independent review failed)

## Reason

`characteristics[treatment]` = `Dihydrotestosterone` on the six LAPC4-ENZA runs (OEI24568, OEI24576, OEI24586,
OEI24596, OEI24606, OEI24612) is not supported. The article (PMID 35689436) states the 1 nM supplement for LAPC4
and says nothing about the supplements of the resistant subline, so the value was carried over by inference.
The second review rated this important. It was the second failure, after the one allowed repair pass.

## What would unblock it

- Set those six cells to `not available`, unless a source states the supplement for the resistant cultures (the
  article cites Hoefer et al. for how resistance was developed; that paper was not read), then update the
  `treatment-dht` claim, uncertainty and limitation in the evidence manifest and review again.
- Submitter confirmation that the sample sheet label `LAPC1_ER` means LAPC4-ENZA. The review found this reading
  supported by the input folder and AGR2 matches in the deposited search files.

## The files here

`PXD031847.sdrf.tsv` (23 rows) as last reviewed, with its evidence manifest and provenance record. The review
found the file mapping, groups and replicate numbering consistent with the deposited sample sheet. RPMI 1640 on
the resistant sublines is also an inference from a sentence naming the parental lines.

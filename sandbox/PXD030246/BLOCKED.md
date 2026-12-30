# PXD030246 blocked

Reason: no-channel-map. No source states which TMT6 channel holds which sample in the three MEF runs (190320_BR_SH, 190501_BR_SH, 190521_BR_SH).
Unblock: the authors' channel-to-sample table for those runs, or a supplementary table that names the channels.

Checked: PRIDE record and complete file list; the bioRxiv preprint full text (10.1101/2022.01.04.474880v1); parameters.txt and
summary.txt of both deposited MaxQuant archives; MEF proteinGroups column headers (channels are numbered only).
Not retrievable: preprint supplement (HTTP 429), article and publisher supplement (HTTP 503), PMC page (browser check),
Europe PMC supplement (not open access).

Also: the MEF search lists a raw file 190320_BR_SH_2 that is not deposited.

Partial result: PXD030246.sdrf.tsv holds only the six HeLa label-free runs (191029_Boris_1-6; BAX-/- vs BAX-/- MARCHF5-/-).
`sdrf-tools reconcile` flags it against the project-level record (TMT, "trypsin"); those refer to the MEF arm and the
protocol wording, and the HeLa search output settles both (see conflicts in the evidence manifest).

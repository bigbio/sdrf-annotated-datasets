# PXD062649: TRO and ferroptosis in osteosarcoma (U2-OS, TMT)

Reason: no-channel-map. The deposit does not say which TMT channel holds which TRO-knockdown or vector-control sample.

Unblock: the submitter provides the channel to sample table (Kd1-3, NC1-3 to 127C, 128N, 128C, 129N, 129C, 130N).

## Checked

- PRIDE record: names samples TMT-Kd1 to Kd3 and TMT-NC1 to NC3 (three biological replicates per group), with no reporter channels.
- File list: 1.raw to 10.raw and Proteome Discoverer 2.4 outputs; no sample sheet.
- `3-74-pd2.4.pdStudy` (and `.bak`): six channels; 127C is typed Control, the other five Sample; no sample names or factor values. One 10-fraction file set.
- Headers of the deposited protein, PSM and quantification tables: channels only.
- No linked publication; a Europe PMC search for the accession found none.

The listing order of the labels in the protocol and the single Control flag do not establish the map.
Protein abundances were not used to assign groups.

## Also to confirm with the submitter

- Instrument: the input-file table says Q Exactive HF-X; the protocol says Exploris 480; the PRIDE instrument field says Q Exactive.
- Run length: the protocol says 90 min; the input-file table shows about 60 min.
- Treatment: the description says proteomics followed cisplatin treatment; the protocol only refers to treatment "as described previously".
- Experiment type is listed as top-down, but the protocol describes tryptic digestion.

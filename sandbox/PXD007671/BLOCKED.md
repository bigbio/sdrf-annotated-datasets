# PXD007671: not ready for datasets/

The text below is the annotating agent's report.

# PXD007671: BLOCKED (no channel-to-sample map)

DiLeu isobaric experiment (MCF7 parental vs PKM2 KO, SCX fractions, 40 raw files). No SDRF was built.

Reason: no source assigns reporter channels to samples or replicates.
- The deposited PSM and protein tables name ten columns (115a to 118b) but each data row holds only six raw and six normalized values, so even the set of channels used is ambiguous.
- Neither table, README.txt, the PRIDE record, the article text (PMC5683091), the supplementary legends (docx) nor the supplementary blot PDF states the channel assignment.
- Supplementary Table 2 (global protein changes), which might name the channels, was not obtained: it is not in the PMC open-access package, the Europe PMC supplementaryFiles endpoint returned a server error, and nature.com returned HTTP 503. No workaround was attempted.
- Whether the _SCX_1/_SCX_2 runs and the two run-number blocks are reinjections or separate preparations is also not stated.

To unblock: the channel-to-sample table (and the meaning of the _1/_2 runs) from the authors, or Supplementary Table 2 if it carries channel headers.

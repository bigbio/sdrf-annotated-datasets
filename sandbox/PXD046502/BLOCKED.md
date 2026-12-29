# PXD046502 BLOCKED

Reason: sample-file mapping and required sample metadata cannot be established for all 24 raw files. The design file names PDAC runs 1, 3, 4, 5 but the deposit holds PDAC 6, 8, 9, 10; the tissue source, treatments and biological replicates of the 8 in vitro runs are not stated in any accessible source.

Unblock: the paper's Methods (Sci Immunol, doi 10.1126/sciimmunol.aeb1459) or a submitter sample sheet covering all raw files, including the PDAC file correspondence and the composition of the heavy super-SILAC standard.

## Checked
- PRIDE record and file list (24 raw files; no publication linked).
- Exp_des.txt: spleen/PDAC pairs with early/late for QEP250924/260924 and QEP240804/240701 runs.
- Listings of 02-20.zip, 19-06.zip and Manzo.zip (EpiProfile output; SILAC light/heavy ratios). Manzo2.zip could not be listed (connection reset / invalid response on repeated tries).
- Europe PMC abstract of PMID 41894555 (subscription full text). bioRxiv preprint 10.1101/2025.01.09.631811 full text refused (HTTP 429); Europe PMC preprint XML returned HTTP 500; iris.unito.it record refused (HTTP 403). The publisher page was not requested.

## Notes for a later annotator
- Raw-header summaries in the zips give Q Exactive HF for the HF runs; the protocol text says Q Exactive Plus (probably the QEP runs).
- Label design: SILAC, each sample light with a heavy super-SILAC histone standard.
- Search: EpiProfile 2.0, propionylation and phenyl isocyanate derivatisation.

# PXD078584 — TMT channel and run map needed

The accession-bound [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD078584) contains 35 RAW files. The [published study](https://doi.org/10.1080/21623945.2026.2680625) compares adipogenic (Pos) with non-differentiating (Neg) mouse embryonic stem cell populations. Its six biological replicates are described as R1–R3 per condition, while many RAW filenames use R1, R3, and R4 and include repeated `_2a`/`_3a` variants.

The deposited [mzTab result](https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/06/PXD078584/03032025_Alsayegh_Quantified_Proteins_Result.mzTab) identifies 11 `RFrac` RAW files as one TMT analysis with nine channels (126 through 130C). Its metadata descriptions give reporter labels only, not the sample or Pos/Neg assignment for each channel. `annotations/evidence/PXD078584/mztab_metadata.txt` retains the accession-bound metadata header.

Needed to annotate safely: the TMT channel-to-sample key; a mapping of the RFrac pool to its biological sources; and clarification of the R1/R3/R4 filename codes and repeat injections relative to the paper's R1–R3 design. No SDRF is approved for this accession.

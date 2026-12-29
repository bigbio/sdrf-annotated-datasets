# PXD007770: not ready for datasets/

The text below is the annotating agent's report.

# PXD007770 - BLOCKED

MED17.11 mouse DRG-like neurons, mycolactone 25 nM vs DMSO, +/- LPS 10 nM; label-free DDA on Q Exactive HF; Morel et al., MCP 2018 (PMC6126388). No SDRF built.

Why blocked:
- The paper and PRIDE state n = 3 per condition (12 samples). Rawfiles.zip holds 13 .raw files: four "Activated_MYCO" runs (1-4).
- The deposited MaxQuant summary, limma target.txt and Perseus files use 11 samples; they omit H03962 (Activated_MYCO_4) and H03950 (NOTactivated_MYCO_2). No source read says why, or what Activated_MYCO_4 is (fourth preparation, repeat, or mislabelled sample).
- Raw headers show 13 different autosampler positions (GB1-GB8, GC1-GC5), which does not establish an independent biological sample.

Sources: PRIDE record; zip listing and raw headers of all 13 runs; MaxQuant parameters.txt and summary.txt; limma Rmd and target.txt; Summaryofresults.xlsx; PMC article page (Europe PMC fullTextXML returned HTTP 500; supplemental tables not read).

To unblock: the authors' statement (or supplementary/Table II entry) of what Activated_MYCO_4 is. The other 12 runs map cleanly to 4 conditions x 3 replicates.

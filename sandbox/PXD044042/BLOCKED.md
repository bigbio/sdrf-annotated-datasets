# PXD044042 - BLOCKED

Reason: No source states which TMTpro reporter channel holds which sample, so the channel map of the RPE1 experiment cannot be established (no-channel-map).

Unblock: The submitter provides the reporter channel (126 ... 135N) of each of the 18 samples: No Dox, 3-4 and 2-3 lines, each BL and Bara, replicates 1-3. They should also confirm that all 14 raw files come from this one plex, and say which runs are the phosphopeptide-enriched ones.

## What is known

- Study: Ledvin et al. 2023, Dev Cell, doi 10.1016/j.devcel.2023.10.002, PMID 37875116, PMC10872926.
- Deposit: 14 raw files (ea14110, ea14111, ea14113-ea14124), Orbitrap Eclipse, Homo sapiens hTERT-RPE1.
- Supplementary workbook mmc4 (RPE1) names 18 quantified samples ({No Dox, 3-4, 2-3} x {BL, Bara} x replicates 1-3), with no reporter labels.
- The column order of that workbook is not a stated channel assignment and was not used as one.
- Methods say "TMT16" / "TMTpro", while 18 samples are quantified. The plex size should be confirmed too.

## What was checked

- PRIDE project record and file list.
- Paper full text (NCBI efetch XML): Methods, figure legends, data availability.
- Publisher supplements mmc1-mmc6 (mmc1 and mmc6 PDF text, mmc2 oligonucleotide table, mmc3-mmc5 workbooks).
- Mendeley Data 10.17632/5f5mhb8yzv.1 file list (images and blots by name; files not downloaded).
- Head of one deposited mzIdentML (ea14110, first 200 kB) and of one mzXML: no channel-to-sample names seen.
- PRIDE directory listing: no design or channel file seen.

## Source access

- Europe PMC full text and supplementaryFiles were refused (HTTP 500; "not open access").
- PMC supplement links returned a "Preparing to download" page, which was not worked around.
- The supplements were served directly by the publisher's content host.
- sdrf-tools channel-evidence failed on the Europe PMC lookup, so the sources above were read by hand.

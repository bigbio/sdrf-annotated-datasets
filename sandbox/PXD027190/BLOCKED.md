# PXD027190: BLOCKED

## Reason
No public source gives the TMT channel-to-sample map, or which samples went into which TMT set. No SDRF was written.

- The study has 12 named samples: DMSO_Control, VCR_Control, DMSO_PCB and VCR_PCB, replicates 1-3 each (column headers of the supplementary tables). A TMT10plex cannot hold 12 samples in one set.
- The raw files form two sets, TMT1 and TMT2, each with enriched and flow-through fractions. No source says which samples are in TMT1 or TMT2, or in which channel.
- The paper says the enriched and un-enriched samples used "two separate TMT10-plex batches, one for the enriched and one for the un-enriched samples". That does not account for the TMT1/TMT2 naming or for 12 samples.
- The PRIDE sample processing protocol says the TMT label design is in Supplemental Table S1. The published supplementary workbook holds normalized intensities under sample names, with no channel or set assignment.

## Evidence checked
- PRIDE record and file list: 97 raw files, 4 mzIdentML and 4 MGF files; no design or sample sheet.
- Full text (PMC8482483).
- Supplementary workbook: all three sheets and the cover-page text box. The ACS figshare copy (article 16632670) is byte-identical.
- The two phosphopeptide mzIdentML files (Scaffold export): a single aggregate sample entry per set, and no channel assignment among the entries searched. The two lysate mzIdentML files and the MGF files were not opened.
- Europe PMC search for the accession: only this paper. No code or data repository is linked from the paper.
- Raw file headers were not read.

## What would unblock it
From the authors: for each of TMT1 and TMT2, the sample in each of the ten channels (including empty, pooled or reference channels), and confirmation that enriched and flow-through fractions of a set share that layout.

## Other points to confirm at the same time
- Fraction counts are 24 enriched and 46 flow-through files for TMT1, and 7 enriched and 20 flow-through files for TMT2. The paper describes 46 fractions consolidated into 18 super-fractions.
- "PhosFT" file names are read as phospho-enrichment flow-through (total proteome) from the mzIdentML sample names, which call those searches "Lysate". This is an inference.
- The treatment text says "in duplicate", while the same section and the supplement show biological triplicates.

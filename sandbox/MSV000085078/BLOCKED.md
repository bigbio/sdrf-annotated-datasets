# MSV000085078 - held after two failed reviews

`S28` and `S29` are swapped in the SDRF. The deposit's `quant/MaxQuant/proteinGroups_Supernatant.txt` shows C. jejuni in the sample 29 run (59 peptides) and almost none in sample 28 (5 peptides, like the pig 4 controls). That supports `Sample_Metadata.tsv` and the raw file names: S28 is mock, loop C1, normal; S29 is ciaD mutant, loop L4, campylobacteriosis. The SDRF follows the MaxQuant experiment labels and Supplementary Table 2, which say the reverse.

To unblock: swap the S28/S29 sample attributes, record the supplement as the rejected source, and run a fresh independent review.

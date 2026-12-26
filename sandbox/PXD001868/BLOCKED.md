# PXD001868: not ready for datasets/

The text below is the annotating agent's report.

# PXD001868 - BLOCKED

No SDRF was built. Kito et al., Mol Cell Proteomics 2015/2016 (PMC4762523), Kluyveromyces lactis on glucose or glycerol.

## What is established
From the PRIDE record and file list: two carbon sources, two sets per condition (exp1, exp2), 24 OFFGEL fractions each (96 zipped raw files), trypsin, LTQ-Orbitrap XL, data-dependent, spectral counting. K. lactis strain NRRL Y-1140 (archive organism field).

## What blocks
- Nothing read says what exp1 and exp2 are (independent cultures, separate preparations of one culture, or repeat analyses). The PRIDE protocols, the abstract, the sister records PXD001865-7 and the header rows of one deposited PSM list are silent. A run label does not establish biological replicates.
- The article was not read: mcponline.org and the Europe PMC PDF returned 403, the PMC page served a reCAPTCHA, and Europe PMC fullTextXML and supplementaryFiles failed with server errors. NCBI efetch gave front matter only. No block was worked around.

To unblock: the article Methods (culture design and number of cultures per carbon source), readable in a normal browser. With that, the file mapping is complete from the file names.

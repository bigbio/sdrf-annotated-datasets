# PXD019666 - BLOCKED (no SDRF)

7 MALDI imzML/ibd runs (mets1a, mets-1c, mets-1d, mets2a, mets2b, mets2b-01, mets2d), slides named PM06-WEHI-METS1A/1C/1D/2A/2B/2D.

Why blocked: what these METS slides contain cannot be established, so characteristics[organism part] and disease per run would be guesses.
- The paper (PMID 34771551, PMC8582378) describes 15 CRC TMAs (primary tumour + normal) and 3 endometrial TMAs; the 15 match the TMA5/6/7 files of PXD019662 and PXD019653. It never mentions METS arrays.
- The PRIDE record is the same project-level text as its sibling accessions (organism part "colon", "epithelial cell"). The METS names suggest metastases, whose organ is not stated anywhere read (record, paper, imzML headers, .dat names, github.com/McDonnell-Lab/MALDI-UNISA-ML).
- Supplement (cancers13215388 s1) fetched from the NIH open-access bucket (PMC8582378): it holds only a TMA layout figure; neither it nor the article full text describes the METS slides.

Available when unblocked (from imzML headers): ultraflex-series MALDI-TOF, continuous ibd, profile, meandering, top down, linescan right left, horizontal line scan, pixel size 10000 um^2 (= 100 um; max dimension 90200 um / 902 px on mets1a) - this contradicts the paper's 70 um. Paper: ultraflextreme, positive reflectron, m/z 800-4500, HCCA, 6 um, trypsin gold, 1000 shots, 2 kHz.

To unblock: the authors' description of the METS1/METS2 arrays (tissue/site, core layout).

# PXD013803 - BLOCKED

Reason: no public source read states which animal, gel band or 2-DE spot any of the 26 raw files holds (no-sample-map).

Unblock: the submitter provides a table of raw file (or header sample ID) to gel (1-DE or 2-DE), band or spot number, animal, sex and trapping period.

## Details

- Data: urinary proteins of wild water voles (Arvicola terrestris), in-gel trypsin digestion, label free, Q Exactive; 26 Thermo raw files.
- The article shows nine 1-DE bands (Figure 4: bands 1-9 from several males and females in three trapping periods) and ten 2-DE spots (Supplementary Figure S5: spots 10-19, male 6, October). It does not link either numbering to a file.
- Raw headers give only sample IDs "2017-10-02 SPOT 1" to "SPOT 16" (16 files) and "2017-10-03 1, 2, 4, 5, 6, 7, A, B, C, D" (10 files), with vial positions. These do not correspond to the band and spot numbers of the article (26 files against 19 labelled gel pieces), and no source defines them.
- The mzIdentML files read refer to the peak lists by file name; the spectrum titles and search comments read name no sample. Supplementary Table S4 lists peptides per protein across several bands, not per file.
- Supplement was read from the PMC open-access bucket (the Europe PMC supplementaryFiles download did not complete; the publisher returned HTTP 503).

## Sources

- https://www.ebi.ac.uk/pride/archive/projects/PXD013803
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/12/PXD013803/
- https://doi.org/10.1038/s41598-019-54935-z (PMC6895148)
- https://pmc-oa-opendata.s3.amazonaws.com/PMC6895148.1/41598_2019_54935_MOESM1_ESM.pdf

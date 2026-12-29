# PXD035723: BLOCKED

Reason: spec-limitation. The deposit is an HDX-MS study whose exchange runs are MS1-only (Bruker impact HD, Mode_ScanMode 0). The column comment[proteomics data acquisition method] is required, allows no reserved word, and no term under PRIDE:0000659 describes MS1-only acquisition.

Unblock: the specification or PRIDE CV provides a truthful term for MS1-only (full-scan) acquisition, or allows the column to be marked not applicable.

## Detail
- The method file was read in 40 of the zipped Bruker .d runs (MRHDX13 series and one MRHDX12 non-deuterated run); all give MS scan mode. The non-deuterated run 16_4_19_MRHDX12C_P84_ND holds only MS level 1 spectra.
- The .d.rar runs were not opened.
- Two small runs named MSMS (p101, p84) are, per the record's protocol, data-dependent identification runs. An SDRF of these two alone would leave out the exchange experiment.
- For a later annotation: the meaning of the state letters and the replicates still has to be established from the article, the analysis spreadsheets or the .hdx projects, which were not read. Each .d archive is listed by PRIDE as an archive, not as the run folder inside it.
- The record names MaxQuant as software, while its data processing protocol describes PEAKS7 and HD-Examiner.

## Sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD035723
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/03/PXD035723/
- https://doi.org/10.1016/j.celrep.2023.112172 (not read)

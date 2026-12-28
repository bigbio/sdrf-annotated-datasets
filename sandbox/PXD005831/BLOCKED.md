# PXD005831 blocked

Reason: 10 of 118 run files have no public sample description, so their organism (Drosophila ISWI or human SNF2H), H4 variant and UV time cannot be established: 4C12.RAW, 4G1.RAW, 4G12.RAW, Ref604_SP_s1_160115.raw, Ref694_ingel_Trp_160304.raw, Ref774_TAC_60.raw, Ref774_TAC_60_A.raw, Ref860_SP14_160915.raw, Ref860_SP15_160915.raw, Ref860_SP16_160915.raw.
Unblock: the submitter provides a file-description table for these runs (remodeler and species, H4 peptide or nucleosome variant, UV time, gel band).

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD005831
- Both deposited file-description tables (https://ftp.pride.ebi.ac.uk/pride/data/archive/2017/02/PXD005831/): they cover the other 108 runs (see PXD005831.run-map.partial.tsv).
- All seven deposited Crossfinder workbooks: their run lists contain none of the 10 files.
- Pfennig_X-linkcandidatesH4-MBPISWI_SNF2H.txt: names some Ref runs with crosslinked peptides and marks Ref860_SP14 as a no-UV reference. It does not describe the samples; Ref604 and Ref860_SP16 are absent.
- Article full text (eLife 10.7554/eLife.21477, PMC5305211): no run-level table.
- First 64 KiB of the 10 raw files: acquisition method and vial position only.

## Notes for a later annotation
- Three experiment types with different settings: H4-peptide/ISWI26-648 crosslinking, ISWI H483B crosslinking, and benzophenone-nucleosome crosslinking.
- Several runs are deposited only as dta, mgf or mzXML peak lists.

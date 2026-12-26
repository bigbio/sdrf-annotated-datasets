# PXD051504
Status: BLOCKED. No SDRF built.

Deposit: SWATH runs 2019-06-03_Bethany_PVATSW_<n>_<r>.wiff for n = 1..12, r = 1..3 (plus one extra run 1_1A), PVAT_1..9, eleven library runs named by mouse (Lib-3h-CF4, CF6, CF7, MR-3-*, MR-5-*, MR-10-*), and heart, kidney and lung runs of another project. No thoracic aorta SWATH runs were found under an aorta name.
Design (paper, PMC12172570): four diet groups (HFD control, methionine restriction 3, 5, 10 days), three mice per group, three technical replicates.
The PRIDE structured metadata (instrument LTQ FT, peanut, ICAT, placeholder keywords) is wrong.

Blocker: nothing read links sample numbers 1..12 to diet group or mouse.
Sources tried:
- PRIDE record and file list.
- Paper full text: no run or sample key.
- Headers of PVATSW_1_1 and PVATSW_10_2 .wiff: acquisition log and vial position only, no group or mouse name.
- Europe PMC supplementaryFiles: the download is cut at 7,397,947 bytes inside the supporting docx, so its text and tables were not read (only embedded images were recovered and not examined).
- The ProteinPilot .group files (3.9 and 5.0 GB) were not opened.
The order of vial numbers in the library file names could suggest CF, MR3, MR5, MR10 for blocks of three, but that is a guess and was not used.

What would unblock it: a sample key from the authors, or the complete supporting information of doi:10.14814/phy2.70405 if it holds per-sample columns.

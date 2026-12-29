# PXD019662 - BLOCKED (no vendor raw files)

MALDI MSI (ultrafleXtreme) of tryptic peptides on colorectal cancer tissue microarrays (PMID 34771551, PMC8582378).

Deposit (50 files):
- 20 .imzML + 20 .ibd pairs, one per TMA slide (5A-5F, 7A-7D) and class (all normal / all tumour). PRIDE labels the .ibd files RAW, but the paper says they were exported as imzML from SCiLS Lab after baseline subtraction; the imzML sourceFile is SCiLS "Combined.sl". They are converted exports, not vendor raw files.
- 10 .dat files, one per slide. No Bruker .d / fid acquisitions are deposited; the .dat files appear to be SCiLS dataset containers and are listed by PRIDE as SEARCH.

The corpus rule allows only vendor raw files in comment[data file], so no SDRF was built. A further limit: each file pools the cores of many patients and no core-to-patient table is deposited, so rows would be pooled samples only.

Sources read: PRIDE record and file list, full text, imzML header, .dat header. Supplementary files were not opened (they cannot change the raw-file blocker).

Unblock: deposit of the Bruker acquisition folders (and ideally the TMA core map).

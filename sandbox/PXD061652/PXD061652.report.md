# PXD061652: BLOCKED

Reason: files-missing. The only deposited raw-data item, Raw_file-X101SC25014188-Z01-J001_B1_43.zip, is a truncated 1,341-byte fragment. It holds a folder entry and the start of one member, Astral-3_8_FPEP250012143-1A.raw (declared about 1.29 GB uncompressed). Its SHA-1 matches the deposited checksum.txt, but its MD5 does not match the submitter's md5.txt. The Match_result, Report and Result archives listed in md5.txt are not deposited. No run can be named in comment[data file].
Unblock: The submitter re-uploads the complete raw files of every run, with a run-to-sample table and the search parameters.

Other problems
- Sources disagree: the paper reports label-free MaxQuant on a Q-Exactive, PRIDE lists Q Exactive HF, DIA and TMT, and the one archive member name begins with 'Astral'.
- The supplementary table has samples cis1-cis3 and con1-con3 (20 mg/kg cisplatin and control mouse testes), but nothing links them to files.

Sources checked
- PRIDE record, file list, FTP directory, checksum.txt, md5.txt: https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/11/PXD061652/
- The deposited zip (read in full, 1,341 bytes)
- Paper: https://doi.org/10.1080/07853890.2026.2612816 (PMC12794697 full text)
- Supplementary Table 1 from the Europe PMC supplementaryFiles archive. The publisher link returned a bot check and was not retried.

No SDRF was written, so there is no provenance record.

# MSV000101802 - BLOCKED pending raw archive replacement and per-sample clinical mapping

Moved from `datasets/MSV000101802/` to `sandbox/MSV000101802/` pending submitter and MassIVE repository remediation.

## What was checked
- MassIVE FTP deposit `massive-ftp.ucsd.edu` (`MSV000101802`) and `other/checksum.txt`: all 10 `raw/DDA_Fraction/*.d.zip` pooled library fractions and 12 of 245 `raw/DIA/*.d.zip` archives (10 pooled QC runs + 2 study sample runs, 3.44-7.11 GB each) are intact, whereas the remaining 233 `raw/DIA/*.d.zip` archives are truncated on the MassIVE FTP server at exact 16 KiB FTP block boundaries (3.59 MiB-5.40 GiB; median 661.6 MiB) and lack the ZIP End-of-Central-Directory record and complete `analysis.tdf_bin` data.
- Publication (`PMC13483364`, Xiong et al., *mSystems* 2026, `doi:10.1128/msystems.00467-26`) and supplementary `msystems.00467-26-s0001.docx`: describes 103 systemic lupus erythematosus (SLE) patients vs 62 healthy controls across 235 fecal DIA runs + 10 pooled QC runs, without a per-run clinical diagnosis mapping table.
- Submitter & MassIVE correspondence (2026-12-08 to 2026-12-14): Wenjun Xiong (Shenzhen People's Hospital) and Jeremy Carver (CCMS/MassIVE Software Developer) confirmed that the intact raw `.d.zip` archives and the per-sample SLE vs healthy control metadata table are being retrieved for manual file replacement on MassIVE.

## What is missing
1. Replacement of the 233 truncated `raw/DIA/*.d.zip` archives on MassIVE so the referenced DIA runs are reprocessable.
2. Public per-sample diagnosis mapping (103 SLE vs 62 healthy controls) for `characteristics[host disease status]` / `factor value[host disease status]`.

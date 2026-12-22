# PXD003003 annotation blocked

PXD003003 (Tong et al., Hum Reprod 2016, PMID 26839151, doi 10.1093/humrep/dew004, closed access, not in PMC) compares macro-, micro- and nano-vesicles from first trimester human placenta (gestation week 11, ex vivo explant culture), 3 biological replicates per vesicle type, LTQ Orbitrap, label-free, gel-based (SDS-PAGE lane cut into 4 molecular-weight fractions, each analysed twice: 6 and 8 CID scans per cycle).

The sample map is clear at bundle level (file name = vesicle type + Placenta1-3), but the run level cannot be enumerated:
- **Deposited files (PRIDE v3 `files/all`, 21, all PXD003003):** 9 `{Macro,Micro,Nano}Vesicles_Placenta{1,2,3}_RAW.zip` (2.1-3.6 GB each), 9 matching `*_mzML.mzML` peak lists, 3 `*_PD.msf` (5.7-6.4 GB). No vendor `.raw` is deposited directly.
- The protocol implies up to 4 gel fractions x 2 analyses = about 8 raw files per zip, but the member names and count are not stated anywhere reachable. Inventing `.raw` names or a fraction/technical-replicate layout would be fabrication; using the zip name in `comment[data file]` would break reprocessing (vendor RAW only).
- The PRIDE FTP directory timed out in the cloud browser (twice), the PRIDE file viewer refuses `.zip`, and the shell has no network, so the zip central directories could not be read.

**Evidence checked:** ProteomeXchange PROXI record; PRIDE v3 project record (sample/data processing protocols) and `files/all`; Europe PMC record for 26839151 (abstract only, `isOpenAccess` N, not in PMC; it lists PRIDE as a data link).

**To unblock:** read the zip central directories (HTTP range request on each `*_RAW.zip`, ~3 GB each) or the `.msf` `WorkflowInputFiles` table for the raw member names; then annotate 9 samples (3 vesicle types x 3 placentae, human, placenta, label-free DDA, LTQ Orbitrap, trypsin, in-gel reduction/alkylation, 4 MW gel fractions) with one row per raw member. Not a duplicate.

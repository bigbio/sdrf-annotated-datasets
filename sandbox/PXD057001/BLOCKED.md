# PXD057001 — BLOCKED

`PXD057001` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD057001)) is held in `sandbox/PXD057001/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Unresolvable run-to-biological-sample identity and run-to-experimental-condition crosswalk (SDRF v2.0.0 §9.2 / Zero Fabrication Tolerance; adversarial review FAIL findings on sample_assignment and experimental_factors). The primary publication (Xiao et al., Zoological Research 2025, PMC12780492) compares four experimental groups (0.1% DMSO vehicle vs. 100 uM Z-VAD-FMK at 2 and 7 days post-evisceration), whereas the only accessible iProX archive (Raw_file-X101SC23112298-Z01-J001_B1_43.zip) contains five Orbitrap Astral DIA .raw files bearing anonymous Novogene LIMS barcodes (Astral-2_24_FPEP230126317-1A.raw through FPEP230126321-1A.raw; vials R:F1-R:F5; DisplayRowNumbers 1, 2, 3, 5, 6 with row 4 absent) and completely blank SeqRow sample/comment/user-text fields. All four deposited search/result archives on iProX (Match_result-X101SC23112298-Z01-J001_B1_43 (1).zip, Result-X101SC23112298_Z01_J001_B1_43.zip, Result-X101SC23112298_Z01_J001_B1_43 (1).zip, and 2ad74b31-80e5-417c-b19f-1606aa7a9204.zip) as well as the duplicate raw archive return HTTP 404 Not Found across all public iProX download endpoints (https/http download.iprox.cn, http download.iprox.org, Aspera HTTP fallback port 8686, and download.jsonp/httpDownloadFile.jsonp resolved URLs). iProX project/subproject API records (IPX0010002000, IPX0010002002, and empty IPX0010002001) have empty sample/replicate/group fields (sampleVal='', replicateVal='', subgroupsInfo=[]), and neither the manuscript nor its sole supplementary PDF (Table S1) provides a filename crosswalk, biological-vs-pooled-vs-technical replicate structure, or role/inclusion status for the fifth acquisition. Publishing distinct unresolved-FPEP* placeholder source names while omitting characteristics[biological replicate] violates SDRF v2.0.0 §9.2 (which encodes distinct source names as independent biological specimens) and cannot encode the study's treatment x sampling-time experimental factors without fabrication. Candidate for sandbox/ pending depositor confirmation (submitter Ke Xiao / lab head Chenghua Li, Ningbo University) or restoration of the 404 search/result archives on iProX.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD057001&outputMode=XML
- https://download.iprox.cn/IPX0010002000/IPX0010002002/IPX0010002002.xml
- https://www.iprox.cn/PMD009Controller/findByProjectId.jsonp (projectId=IPX0010002000)
- https://www.iprox.cn/PMD009Controller/findBySubProjectId.jsonp (subProjectId=IPX0010002002 and IPX0010002001)
- https://www.iprox.cn/PMD009Controller/findFilesBySubProjectID.jsonp (subProjectId=IPX0010002002)
- https://www.iprox.cn/PMD009Controller/download.jsonp and DDF008Controller/httpDownloadFile.jsonp (all 9 listed fileIds)
- https://www.iprox.cn/proxi/datasets/PXD057001
- https://www.omicsdi.org/ws/dataset/iprox/PXD057001
- https://download.iprox.cn/IPX0010002000/IPX0010002002/Raw_file-X101SC23112298-Z01-J001_B1_43.zip (HTTP 200; ZIP64 central directory + Finnigan RAW v66 FileHeader/SeqRow/SampleExtensionInfo/embedded Orbitrap Astral method for all 5 .raw members)
- HTTP/HTTPS/port-8686 checks on download.iprox.cn and download.iprox.org for Match_result-X101SC23112298-Z01-J001_B1_43 (1).zip, Result-X101SC23112298_Z01_J001_B1_43.zip, Result-X101SC23112298_Z01_J001_B1_43 (1).zip, 2ad74b31-80e5-417c-b19f-1606aa7a9204.zip, and Raw_file-X101SC23112298-Z01-J001_B1_43 (1).zip (all HTTP 404 Not Found)
- https://europepmc.org/articles/PMC12780492 (PMID 40923302; DOI 10.24272/j.issn.2095-8137.2025.147; full text and Figures 1-8 including Figures 3A and 6A)
- https://www.zoores.ac.cn/fileZR/journal/article/zr/newcreate/8fac6de1-4099-4d96-9c53-f08b665b07f1.pdf (sole journal supplement verified from article_meta_data JSON; all 8 pages including Supplementary Table S1)
- Web searches across GitHub, Zenodo, Figshare, OSF, ScienceDB, NGDC/CNCB, and English/Chinese literature for PXD057001, IPX0010002000, IPX0010002002, X101SC23112298, FPEP230126317-321, 2077890.fasta, and authors Ke Xiao / Chenghua Li

## Files

- `sandbox/PXD057001/BLOCKED.md` — this note
- `sandbox/PXD057001/PXD057001.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD057001/PXD057001.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD057001/PXD057001.sdrf.tsv` — local draft artifact, preserved for reference only

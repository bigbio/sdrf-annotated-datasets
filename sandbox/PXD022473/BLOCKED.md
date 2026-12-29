# PXD022473: blocked

**Reason:** No source states which fraction the four deposited runs (1, 6, 7, M) hold.

**Unblock:** The submitters state, for each of 1.d, 6.d, 7.d and M.d, the Triton X-100 concentration and purification step (crude extract, DEAE-Sepharose or Q-Sepharose), the growth culture or biological replicate, and whether the M run belongs to this study.

## Study

Haloferax mediterranei (R-4) membrane fraction after anaerobic growth with nitrate; Triton X-100 micelles analysed by LC-MS/MS on an Agilent 6550 QTOF. Spectrum counting, label-free (PMID 33363526, PMC7754194).

## What was checked

- PRIDE project record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD022473 and .../PXD022473/files/all. Runs are 1, 6, 7 and M; no sample table.
- Paper, https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7754194/fullTextXML: no run or file names.
- Supplement Data_Sheet_1.docx (https://doi.org/10.3389/fmicb.2020.605859.s001, also in the Europe PMC supplementaryFiles of PMC7754194): Tables S1 to S4 are crude extract with 10% Triton X-100, crude extract with 20% Triton X-100, DEAE-Sepharose eluate and Q-Sepharose eluate, each "from 3 LC-MS/MS runs". The tables are not labelled with run or file names.
- Search results 1/6/7/M.pep.xml: Spectrum Mill settings and folder names (QTOF-id-13/1, /6, /7; id-41/M); no sample descriptions.
- Headers of 6.mzXML and 7.mzXML: parent file paths only.
- Acquisition metadata (sample_info.xml and Worklist.xml) inside 1.d-003.rar, 6.d-002.rar, 7.d-001.rar and M.d.zip, from https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/12/PXD022473/: sample names are "Rosa1", "6", "7" and "M"; sample information and sample group fields are empty or absent. Acquisition dates are 2016-07-12 (1), 2016-07-27 (6, 7) and 2018-07-26 (M).

## Further concerns

- Four conditions and four runs do not give a mapping: M was acquired two years later, from a different folder and with a different method file, and pairing by order or by protein content would be inference.
- The paper reports 3 LC-MS/MS runs per table and two biological replicates; at most one run per name is deposited, and the PRIDE submission is PARTIAL.

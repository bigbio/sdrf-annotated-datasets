# PXD047519: Mesenteric Adipose-Derived Exosomal TINAGL1 Enhances Intestinal Fibrosis in Crohn's Disease via SMAD4

Reason: Required column comment[cleavage agent details] has no supporting preparation evidence in any public source for IPX0007680001 (T480_FAIMS_LFQ_CJEZKT045_A870_01.raw through T480_FAIMS_LFQ_CJEZKT045_A870_06.raw). PMC11976418 Methods state only that exosome proteomics used a label-free quantification approach at Echo Biotech Co., Ltd (Beijing, China) without naming any protease or citing a protocol; sole supplementary file mmc1.docx contains only Figures S1-S9; ProteomeCentral XML, IPX0007680001.xml, and iProX subproject API fields (experimentprotocol, informaticsprotocol, fixedModiVal, variableModiVal, maxMissedcleavageVal) are null/empty; Protein.Search_data.txt.gz is a protein-level Sequest HT export with no enzyme or peptide sequence columns; all six Thermo Orbitrap Exploris 480 .raw headers confirm bottom-up peptide DDA (Application Mode=Peptide, MIPS Mode=Peptide, Include charge state(s)=2-6, Scan Range 350-1500 m/z) without digestion metadata; and empirical precursor-mass matching cannot distinguish Trypsin alone from Trypsin/Lys-C co-digestion. Because ms-proteomics@2.0.0 requires comment[cleavage agent details] with allow_not_available=false (rejecting 'not available' and empty cells), 'not applicable' applies only to undigested/top-down runs, PSI-MS (MS:1001044/MS:1001045) defines no unknown-protease term, and independent adversarial review explicitly rejected the unconfirmed Trypsin default and instructed withholding approval until preparation evidence or author confirmation is obtained, this dataset is blocked pending submitter/author confirmation rather than fabricating a cleavage agent.

Unblock: Obtain the Echo Biotech / QLbio sample-preparation protocol, a deposited Proteome Discoverer .msf/.pdStudy workflow export, or author confirmation from Yidong Chen (chenyidongkyle@gmail.com) / Liangru Zhu (zhuliangru@hust.edu.cn) specifying the exact proteolytic digestion agent(s) used for IPX0007680001 (A870_01.raw..A870_06.raw).

## Checked

- `http://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD047519&outputMode=XML`
- `http://download.iprox.org/IPX0007680000/IPX0007680001/IPX0007680001.xml`
- `http://www.iprox.org/page/subproject.html?id=IPX0007680001`
- `https://pmc.ncbi.nlm.nih.gov/articles/PMC11976418/`
- `https://doi.org/10.1016/j.jare.2024.05.016`
- `https://pmc-oa-opendata.s3.amazonaws.com/PMC11976418.1/mmc1.docx`
- `https://www.ebi.ac.uk/biostudies/studies/S-EPMC11976418`
- `http://download.iprox.org/IPX0007680000/IPX0007680001/Protein.Search_data.txt.gz`
- `http://download.iprox.org/IPX0007680000/IPX0007680001/T480_FAIMS_LFQ_CJEZKT045_A870_01.raw..06.raw`
- `https://www.ebi.ac.uk/ols4/api/ontologies/ms/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FMS_1001045/hierarchicalDescendants`

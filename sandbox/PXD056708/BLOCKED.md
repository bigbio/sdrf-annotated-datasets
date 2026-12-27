# PXD056708 — BLOCKED

`PXD056708` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD056708)) is held in `sandbox/PXD056708/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Run-to-biological-sample identity (whether the six deposited LC-MS runs pH7-1.zip..pH7-3.zip and pH9-1.zip..pH9-3.zip originate from six independent bacterial cultures/MV preparations [biological replicates, n=3 per nominal starting pH] or from split aliquots/separate FASP preparations of two bulk MV preparations [one per starting pH], and whether replicate indices 1-3 are paired across pH groups) cannot be verified from any public literature, supplementary file, search output, raw header, or repository record. Under SDRF-Proteomics v2.0.0 section 9.2, assigning six distinct source names (even with characteristics[biological replicate] omitted) asserts six independent biological samples, whereas collapsing them to two source names asserts technical replicates — either choice would fabricate unverified biological design without depositor confirmation. Although SampleInfo.xml shows six distinct autosampler positions (Slot2:04-Slot2:09, Injections=1) with six different injection volumes (5.4, 6.2, 4.9, 6.6, 2.3, 7.3 uL) ruling out repeated LC-MS re-injections from a single peptide vial, and Figure 3B / txt/proteinGroups.txt analyze two groups of three runs (PH7_1..3 vs PH9_1..3), no culture- or MV-preparation-to-run crosswalk is published anywhere. Candidate for sandbox/ pending confirmation from dataset submitter Zijian Yuan (yuanzj5@mail2.sysu.edu.cn) or corresponding author/lab head Lihong Guo (guolh5@mail.sysu.edu.cn). Note: all other adversarial review defects (nominal starting culture-medium pH vs sampling-location pH citing Supplementary Figure S1A, and ontology-backed custom headers NCIT:C70713 characteristics[biospecimen type] with GO:0097691 bacterial extracellular vesicle and MS:1001013 comment[database name]) have been resolved in the WIP scratchpad tables and evidence manifest.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD056708 (ProteomeXchange XML — lists 6 raw zip files + search.zip; no sample/replicate table)
- http://www.iprox.org/page/project.html?id=IPX0009904000 and IPX0009904001.xml (iProX XML and live backend JSONP PMD009Controller/findByProjectId.jsonp + findBySubProjectId.jsonp — sampleVal, replicateVal, subgroupsInfo, and experimentprotocol are all empty)
- https://doi.org/10.3390/microorganisms13061344 / https://pmc.ncbi.nlm.nih.gov/articles/PMC12195402/ (Yuan et al., Microorganisms 2025, 13(6):1344, full text + OA PDF + Figures 1-6 — Methods 2.1, 2.2, 2.5 and Results 3.3 / Figure 3B give no biological-vs-preparation replicate provenance for proteomics; n=3 statements apply only to growth/CFU, BCA/NTA, CCK-8, and ELISA assays; MDPI open peer-review report URL returns HTTP 404)
- https://mdpi-res.com/d_attachment/microorganisms/microorganisms-13-01344/article_deploy/microorganisms-13-01344-s001.zip (Publisher supplement: Supplementary Material.pdf Tables S1-S2 are aggregate proteomics lists without per-run IDs; Figure S1A documents 9 h pH drift; Tables S3-S4 and Metabolites Excel sheets pos/neg are metabolomics with pH7-1..6, pH9-1..6, QC-1..3 and no proteomics crosswalk)
- http://download.iprox.org/IPX0009904000/IPX0009904001/search.zip (All 12 MaxQuant 1.6.14.0 txt output tables inspected: summary.txt, parameters.txt, proteinGroups.txt; no mqpar.xml, experimentalDesignTemplate.txt, or biological specimen crosswalk)
- http://download.iprox.org/IPX0009904000/IPX0009904001/pH7-1.zip..pH9-3.zip (All 6 raw Bruker archives listed [37 files each]; all 6 SampleInfo.xml, all 6 analysis.tdf GlobalMetadata, plus pH7-1 execution-log.txt, system-info.txt, submethods.xml, and HyStar PDF report inspected — confirm 6 vials Slot2:04..09 with distinct injection volumes 2.3-7.3 uL and SampleIDs P20220401616_PH7_1..PH9_3, but empty Description fields and no upstream culture/MV-prep crosswalk)
- https://doi.org/10.1128/jb.00377-25 / https://pmc.ncbi.nlm.nih.gov/articles/PMC12632260/ (Companion paper Chan et al., Journal of Bacteriology 2025 by the same group — follow-up stress-tolerance/transcriptomics study, no PXD056708 proteomics design metadata)
- Web searches (English and Chinese) for PXD056708, IPX0009904000, IPX0009904001, P20220401616, and author names (Zijian Yuan / Wenling Huang / Lihong Guo) — no external GitHub/Zenodo/Figshare/thesis crosswalk found

## Files

- `sandbox/PXD056708/BLOCKED.md` — this note
- `sandbox/PXD056708/PXD056708.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD056708/PXD056708.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD056708/PXD056708.sdrf.tsv` — local draft artifact, preserved for reference only

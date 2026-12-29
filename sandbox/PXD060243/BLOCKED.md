# PXD060243 — BLOCKED

`PXD060243` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD060243)) is held in `sandbox/PXD060243/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Unresolvable BLOCKER (organism-part) under sdrf-tools rules (PR #263) combined with unpublished dataset and undefined multiplexed experimental groups/replicates. After exhausting ProteomeXchange XML/PROXI, iProX project/subproject JSON and XML (IPX0010989000 / IPX0010989001), all 15 deposited files (BMK172_F1..10.raw headers, BMK172_F_Proteins.xlsx, BMK220614-AX547-ZX01-0101_Normalized.txt, meta_data.cfg, peptide_parameter.txt, protein_parameter.txt), the paired NCBI BioProject PRJNA1214154 (32 fecal/mucus rat metagenome BioSamples SAMN46358794-SAMN46358825), and exhaustive literature/preprint/ORCID/grant searches (Jing Yan ORCID 0000-0002-0307-1635; Wenhui Zhao ORCID 0009-0001-5460-6353; NSFC grant 31801172), no publication, preprint, supplement, or repository protocol exists. No public source names the anatomical tissue/organism part sampled for the TMTpro proteomics experiment (inferring 'colon', 'colonic mucosa', 'distal colon', 'large intestine', or 'intestine' solely from the disease title 'experimental colitis' / 'intestinal barrier integrity' or from detected rat proteins such as Myh11, Acta2, Muc2, Fcgbp, Clca1, Vil1, Krt20, Zg16, and Slc26a3 would fabricate undocumented anatomical specificity). In addition, neither of the two deposited TMTpro channel coding schemes (ND1-3/DND1-3/KD1-3/DKD1-3 in BMK172_F_Proteins.xlsx; Y1-3/M1-3/C1-3/DSS1-3 in BMK220614-AX547-ZX01-0101_Normalized.txt) is defined in any public source (nor aligned to PRJNA1214154 groups saline/DSS/EC/WH), and biological-vs-technical replicate status of the 1-3 suffixes is unverified. Per sdrf-tools rules ('send the SDRF to manual curation') and Zero Fabrication Tolerance, PXD060243 is blocked for manual curation / sandbox pending publication or depositor confirmation (Wenhui Zhao, zwx9790@163.com; Jing Yan, yanjing@ymun.edu.cn).

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD060243
- https://proteomecentral.proteomexchange.org/api/proxi/v0.1/datasets/PXD060243
- https://www.iprox.cn/page/project.html?id=IPX0010989000
- https://www.iprox.cn/PMD009Controller/findByProjectId.jsonp (projectId=IPX0010989000; NSFC grant 31801172; publicationInfo=[])
- https://www.iprox.cn/PMD009Controller/findBySubProjectId.jsonp (subProjectId=IPX0010989001, language=en and zh; empty protocols/descriptions/tissue)
- http://download.iprox.org/IPX0010989000/IPX0010989001/IPX0010989001.xml
- http://download.iprox.org/IPX0010989000/PX_IPX0010989000.xml
- http://download.iprox.org/IPX0010989000/IPX0010989001/BMK172_F_Proteins.xlsx (all 69 columns and docProps XML)
- http://download.iprox.org/IPX0010989000/IPX0010989001/BMK220614-AX547-ZX01-0101_Normalized.txt
- http://download.iprox.org/IPX0010989000/IPX0010989001/meta_data.cfg
- http://download.iprox.org/IPX0010989000/IPX0010989001/peptide_parameter.txt
- http://download.iprox.org/IPX0010989000/IPX0010989001/protein_parameter.txt
- http://download.iprox.org/IPX0010989000/IPX0010989001/BMK172_F1.raw .. BMK172_F10.raw (file headers, 3 MB method header of F1, 60 MB spectral slice of F5)
- https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1214154 (paired microbiota BioProject submitted 2025-01-22 by Youjiang Medical University for Nationalities; 32 fecal/mucus rat metagenome BioSamples SAMN46358794-SAMN46358825; no proteomics tissue or publication)
- https://orcid.org/0000-0002-0307-1635 (Jing Yan ORCID works list; no Meconopsis horridula / Exallage chrysotricha publication)
- https://orcid.org/0009-0001-5460-6353 (Wenhui Zhao ORCID works list; 0 works)
- Europe PMC (including preprints SRC:PPR), PubMed, PMC, CrossRef, DataCite, Figshare, Zenodo, and English/Chinese web searches for PXD060243, IPX0010989000, PRJNA1214154, NSFC 31801172, Meconopsis horridula, Exallage chrysotricha, Hedyotis chrysotricha, Jing Yan (严静), Wenhui Zhao (赵文慧), Youjiang Medical University for Nationalities, Jining Medical University, and Jiangsu College of Nursing

## Files

- `sandbox/PXD060243/BLOCKED.md` — this note
- `sandbox/PXD060243/PXD060243.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD060243/PXD060243.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD060243/PXD060243.sdrf.tsv` — local draft artifact, preserved for reference only

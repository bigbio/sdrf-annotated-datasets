# PXD060995 — BLOCKED

`PXD060995` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD060995)) is held in `sandbox/PXD060995/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Unpublished deposit ('Dataset with its publication pending', MS:1002858) lacking any author sample key, experimental arm mapping, biological-vs-technical replicate specification, or stated anatomical specimen site. Exhaustive searches across ProteomeXchange, iProX API (including newly retrieved subproject protocols in findBySubProjectId.jsonp), all 18 Bruker raw archive headers/methods, deposited FragPipe/MSFragger TSV outputs, Europe PMC, PubMed, CrossRef, OpenAlex, Unpaywall, Semantic Scholar, GitHub, Zenodo, and web search confirm: (1) Run-to-biological-sample independence and group assignments cannot be verified — the 18 raw files carry only opaque service-provider IDs (166a-183a across two LC batches: 166a-182a on 2024-02-16 in 20240207_MWY-24-366-a_18ge_mouse_LFQ at 800 bar loading, and singleton 183a on 2024-02-24 in 20240223_MWY-24-366-a_1ge_LFQ at 700 bar loading), with no record stating whether runs are 18 independent mice, pooled samples, paired tissues, or repeat preparations, nor which runs correspond to control, DSS colitis, or YPTYF treatment arms (causing adversarial review FAIL on experimental_design and violating SDRF v2.0.0 section 9.2 if distinct source names are published without verified biological independence). (2) Anatomical organism part is unstated in every author/repository source (even the recovered iProX experimentprotocol describes liquid-nitrogen grinding, 8M urea lysis, 10 mM DTT reduction, 50 mM iodoacetamide alkylation, and overnight Promega trypsin digestion without naming the tissue/organ); encoding 'not available' fails the enforced sdrf-tools rules corpus BLOCKER gate, while inferring 'colon' from protein markers failed adversarial review (Finding #1). (3) Repository species metadata conflict (PX/iProX declare Rattus rattus NCBITaxon:10117 and filenames contain 'human', while titles say 'Mice', 17/18 acquisition paths contain '18ge_mouse_LFQ', and combined_protein.tsv identifies 6,986 Mus musculus protein groups) and no search parameter file is deposited. Candidate for sandbox/ pending publication or depositor confirmation.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD060995
- https://www.iprox.cn/page/project.html?id=IPX0011150000
- http://www.iprox.org/page/subproject.html?id=IPX0011150001
- https://www.iprox.cn/iprox/project/findByProjectId.jsonp (projectId=IPX0011150000)
- https://www.iprox.cn/iprox/subproject/findBySubProjectId.jsonp (subProjectId=IPX0011150001)
- http://download.iprox.org/IPX0011150000/IPX0011150001/IPX0011150001.xml
- http://download.iprox.org/IPX0011150000/IPX0011150001/combined_protein.tsv
- http://download.iprox.org/IPX0011150000/IPX0011150001/combined_ion.tsv
- http://download.iprox.org/IPX0011150000/IPX0011150001/1_MWY-24-366-a_DDA_human_166a_Slot1-35_1_10761.d.zip (SampleInfo.xml, hystar.method, microTOFQImpacTemAcquisition.method, analysis.tdf)
- http://download.iprox.org/IPX0011150000/IPX0011150001/1_MWY-24-366-a_DDA_human_167a..183a_*.d.zip (SampleInfo.xml, hystar.method, microTOFQImpacTemAcquisition.method)
- Europe PMC REST API (queries: PXD060995, IPX0011150000, Yunpi Tongyi, YPTYF, Qiongqiong Lu + colitis, Fengliang Tian + colitis, Jian Zeng + colitis, Xiaolong Du + colitis, Chongqing Traditional Chinese Medicine Hospital + colitis/proteomics, SHP-2 + colitis + p38MAPK)
- NCBI PubMed E-utilities (queries: Tian F + colitis, Lu Q + colitis, Lu Qiongqiong, Chongqing Traditional Chinese Medicine Hospital + colitis, Yunpi/YPTYF, SHP-2 + colitis 2025-2027)
- CrossRef REST API (queries: Yunpi Tongyi, YPTYF SHP-2, DSS-Induced Colitis SHP-2 ERK p38MAPK, Fengliang Tian + colitis, Qiongqiong Lu + proteomics; inspected DOI 10.1016/j.phymed.2026.159101 and its 30 references)
- OpenAlex API, Unpaywall API, Elsevier Article API (verified 10.1016/j.phymed.2026.159101 is a separate transcriptomics/IL-17/NF-kB study)
- Semantic Scholar API, GitHub repository search API, Zenodo records API, and Google Web Search (English and Chinese queries)

## What Would Unblock This Dataset

['Author/depositor sample sheet or published manuscript linking run IDs 166a-183a to biological animal/pool IDs, replicate type (biological vs technical/re-run, especially for delayed singleton batch 183a), and experimental arms (healthy control, DSS colitis model, YPTYF dose/treatment groups).', 'Author confirmation of the sampled anatomical site (characteristics[organism part]) and specimen preparation (characteristics[material type]).', 'Author confirmation of specimen species (Mus musculus vs Rattus rattus) and database search configuration (fixed/variable modifications including N-terminal acetylation scope, precursor/fragment mass tolerances, and FASTA database release).']

## Files

- `sandbox/PXD060995/BLOCKED.md` — this note
- `sandbox/PXD060995/PXD060995.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD060995/PXD060995.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD060995/PXD060995.sdrf.tsv` — local draft artifact, preserved for reference only

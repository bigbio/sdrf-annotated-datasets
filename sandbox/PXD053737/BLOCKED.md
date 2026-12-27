# PXD053737 — BLOCKED

`PXD053737` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD053737)) is held in `sandbox/PXD053737/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Run-to-biological-sample identity, biological replication/pooling independence, and clinical group definitions cannot be verified from any public source without depositor confirmation (confirmed by independent adversarial review FAIL). Specifically: (1) PXD053737 / IPX0009222000 is an unpublished iProX partial submission (MS:1002858 publication pending; no publication, preprint, thesis, or linked repository exists through Dec 2026). (2) All nine deposited Thermo .raw files (Exp141102..Exp141110_KF20221100257_HFX4_DIA_200ng_20221129_F1_R1.raw) have blank SeqRow sample-identifier fields (only vials H2-H10 and sequential UTC timestamps on 2022-11-29), while the sole deposited quantitative table (PDB-2022-0158search.xlsx, sheet PDB-2022-0158.P.vs.N.Differenti) lists columns A01-A03, B01-B03, C01-C03 with no filenames, vial IDs, or sample crosswalk; indirect MS1 peptide matching exhibits candidate swaps (A03/B01, C01/C02) and marker-sensitive rankings and cannot establish the exact file-to-sample mapping. (3) No source states whether the nine profiles represent nine independent individual patients, pooled plasma samples (e.g., pools drawn from the 15 IP, 19 healthy, and 12 CP subjects mentioned only in the Western blot validation protocol), split aliquots, or repeated sampling. Under SDRF-Proteomics v2.0.0 section 9.2, both assigning numbered characteristics[biological replicate] and emitting nine distinct neutral/run-derived source names with characteristics[biological replicate] omitted declare nine independent biological samples to downstream tools, fabricating biological sample independence and sample size. (4) No source defines what clinical diagnoses or experimental conditions correspond to groups A, B, and C, nor provides per-sample sex, age, ancestry, individual ID, or search configuration (modifications/tolerances). The authors' prior publication (PMID 38092132 / DOI 10.1016/j.micpath.2023.106458) and its paired NCBI BioProject (PRJNA999049, samples S1-S30) are a separate 30-subject vaginal microbiota sequencing study with no subject or run crosswalk to these nine plasma DIA runs. Candidate for sandbox/ pending depositor confirmation.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD053737
- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD053737&outputMode=JSON
- https://www.iprox.cn/page/project.html?id=IPX0009222000
- https://www.iprox.cn/page/subproject.html?id=IPX0009222001
- http://download.iprox.org/IPX0009222000/IPX0009222001/IPX0009222001.xml
- http://download.iprox.org/IPX0009222000/IPX0009222001/PDB-2022-0158search.xlsx
- http://download.iprox.org/IPX0009222000/IPX0009222001/Exp141102_KF20221100257_HFX4_DIA_200ng_20221129_F1_R1.raw (header, SeqRow, method, MS1)
- http://download.iprox.org/IPX0009222000/IPX0009222001/Exp141103_KF20221100257_HFX4_DIA_200ng_20221129_F1_R1.raw (header, SeqRow, method, MS1)
- http://download.iprox.org/IPX0009222000/IPX0009222001/Exp141104_KF20221100257_HFX4_DIA_200ng_20221129_F1_R1.raw (header, SeqRow, method, MS1)
- http://download.iprox.org/IPX0009222000/IPX0009222001/Exp141105_KF20221100257_HFX4_DIA_200ng_20221129_F1_R1.raw (header, SeqRow, method, MS1)
- http://download.iprox.org/IPX0009222000/IPX0009222001/Exp141106_KF20221100257_HFX4_DIA_200ng_20221129_F1_R1.raw (header, SeqRow, method, MS1)
- http://download.iprox.org/IPX0009222000/IPX0009222001/Exp141107_KF20221100257_HFX4_DIA_200ng_20221129_F1_R1.raw (header, SeqRow, method, MS1)
- http://download.iprox.org/IPX0009222000/IPX0009222001/Exp141108_KF20221100257_HFX4_DIA_200ng_20221129_F1_R1.raw (header, SeqRow, method, MS1)
- http://download.iprox.org/IPX0009222000/IPX0009222001/Exp141109_KF20221100257_HFX4_DIA_200ng_20221129_F1_R1.raw (header, SeqRow, method, MS1)
- http://download.iprox.org/IPX0009222000/IPX0009222001/Exp141110_KF20221100257_HFX4_DIA_200ng_20221129_F1_R1.raw (header, SeqRow, method, MS1)
- https://doi.org/10.1016/j.micpath.2023.106458 (PMID 38092132 — prior vaginal microbiota paper by Guo X, Hong X et al.; all 6 citing works checked via OpenAlex, Europe PMC, and PubMed)
- https://www.ncbi.nlm.nih.gov/bioproject/PRJNA999049 (Southeast University vaginal swab sequencing BioProject S1-S30 linked to prior paper; no plasma run crosswalk)
- Europe PMC full-text & preprint search (PXD053737, IPX0009222000, IPX0009222001, Aptikon, 7690008298, hongxiang@seu.edu.cn, gxj20220812@163.com, Southeast University + chorioamnionitis)
- PubMed E-utilities search (Guo X, Hong X, Wang B, Yu H + chorioamnionitis / Southeast University)
- OpenAlex API author bibliographies 2022-2026 (Xiang Hong A5006611982, Hong Yu A5101786592, Bei Wang A5100349952, Dongyan Qiao A5040048545) and citation graph of W4389537995
- Crossref API search (chorioamnionitis + Xiang Hong / Xiaojun Guo / deposit title)
- Zenodo API, GitHub API, ENA Portal API, PRIDE Archive v3 API, and English/Chinese web search (including CNKI/thesis queries for Southeast University chorioamnionitis plasma proteomics)

## Files

- `sandbox/PXD053737/BLOCKED.md` — this note
- `sandbox/PXD053737/PXD053737.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD053737/PXD053737.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD053737/PXD053737.sdrf.tsv` — local draft artifact, preserved for reference only

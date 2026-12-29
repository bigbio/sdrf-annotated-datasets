# PXD040009 — BLOCKED

`PXD040009` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD040009)) is held in `sandbox/PXD040009/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

PXD040009 (iProX IPX0004494000 / IPX0004494001) is a multiplexed TMT11-plex proteomics dataset (3 TMT11 plexes: TMT1, TMT2, TMT3 x 20 high-pH RPLC fractions = 60 Thermo Q Exactive HF-X .raw files) with NO recoverable channel-to-sample map in any public source. Both the origin paper STAR Methods (Qu et al., Cell Metabolism 2023, PMID:37040763, DOI:10.1016/j.cmet.2023.03.013) and iProX subproject protocol state only that channel 131C is a pooled internal reference across all cynomolgus monkey liver samples while 'other experimental samples were randomly labeled with the other ten channels'. Maxquant_output.rar contains only peptides.txt and proteinGroups.txt with generic numeric channel headers (Reporter intensity corrected 1..11 TMT1..TMT3), confirming all 33 channels (30 experimental sample channels + 3 reference 131C channels) are populated (~8,144-8,249 quantified protein groups per channel), whereas the manuscript only reports n=5 DT-109 vs n=5 vehicle endpoint livers (10 samples) in Figures 4F and S5B without specifying which plexes/channels correspond to which animals, treatment groups, or timepoints.

## Public Sources Checked

- ProteomeXchange XML (https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD040009&outputMode=XML)
- iProX PROXI JSON (https://www.iprox.cn/proxi/datasets/PXD040009)
- iProX Project & Subproject API (IPX0004494000 / IPX0004494001 via PMD009Controller/findByProjectId.jsonp and findBySubProjectId.jsonp; verified IPX0004494002 empty)
- iProX deposited IPX0004494001.xml (http://download.iprox.org/IPX0004494000/IPX0004494001/IPX0004494001.xml)
- iProX deposited Maxquant_output.rar (http://download.iprox.org/IPX0004494000/IPX0004494001/Maxquant_output.rar -> peptides.txt and proteinGroups.txt; no mqpar.xml, summary.txt, or experimentalDesignTemplate.txt)
- Thermo .raw headers (X_20210512_CCS_liver_TMT1_Pro_F01.raw and X_20210512_CCS_liver_TMT2_Pro_F01.raw)
- Origin paper full text + STAR Methods (Qu et al., Cell Metabolism 35:742-757.e1-e10, 2023, PMID:37040763, DOI:10.1016/j.cmet.2023.03.013, PII:S1550413123000918; Elsevier open-access PDF 1-s2.0-S1550413123000918-mmc3.pdf)
- Supplemental Information PDF (https://ars.els-cdn.com/content/image/1-s2.0-S1550413123000918-mmc1.pdf; Figures S1-S7, Tables S1-S4)
- Supplemental Source Data Data S1 Excel (https://ars.els-cdn.com/content/image/1-s2.0-S1550413123000918-mmc2.xlsx; 65 sheets, no Fig 4F or Fig S5 proteomics tables)
- Mendeley Data cited in Data Availability (https://doi.org/10.17632/xn78zxkfjc.1; all 12 folders and 65 xlsx files enumerated via public-api/datasets/xn78zxkfjc/folders/1)
- PubMed / PMC ID Converter / Europe PMC / OpenAlex / CrossRef / Unpaywall (PMID:37040763 not in PMC; CC-BY 4.0 publisher version only)
- Paired multi-omics repositories cited in paper: NCBI SRA/ENA PRJNA860095, PRJNA859546, PRJNA865025, and MetaboLights MTBLS5005 (s_MTBLS5005.txt)
- External repository & web searches: Zenodo, BioStudies, GitHub, and web search for PXD040009 / IPX0004494000 / xn78zxkfjc / X_20210512_CCS_liver

## Files

- `sandbox/PXD040009/BLOCKED.md` — this note
- No SDRF was built (see reason above).

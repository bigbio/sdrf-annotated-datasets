# PXD072547 — BLOCKED

`PXD072547` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD072547)) is held in `sandbox/PXD072547/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Publication pending (ProteomeXchange MS:1002858; iProX IPX0014939000 / IPX0014939001 with empty sample/data-processing protocols) and zero primary sources name the human clinical specimen (characteristics[organism part]). Asserting 'feces' or any anatomical term from host protein abundance shares in Protein_SummaryStat_styled.xlsx fails independent adversarial review (omission_safety / unsupported-value), while setting characteristics[organism part] to 'not available' fails the mandatory bigbio/sdrf-annotated-datasets curation gate (sdrf-tools rules exit 1 BLOCKER: '`not available` is not an organism part: find the tissue or fluid in the paper, the repository record or the supplement, or send the SDRF to manual curation'). Compounding unverified metadata: neither experimental group code ('PD' vs 'HC') nor clinical disease status is defined in any primary source (characteristics[disease] = 'not available' across all 60 runs), donor independence vs longitudinal pairing is undocumented for six PD header pairs sharing reversed numeric codes (D15/15D, D16/16D, D20/20D, D23/23D, D30/30D, D40/40D), required comment[cleavage agent details] has no protocol/search-config backing (inferred only from a partial unspecific Sage check of 1/60 files, PD9.raw), and depositor search modifications/tolerances are completely absent. A repaired, spec-valid, zero-fabrication draft SDRF (60 rows x 36 columns) and updated evidence_manifest.json have been built for sandbox/ or manual curation pending publication release or depositor confirmation.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD072547&outputMode=XML
- https://www.iprox.cn/page/project.html?id=IPX0014939000
- https://www.iprox.cn/proxi/iprox/project?projectId=IPX0014939000
- http://download.iprox.org/IPX0014939000/IPX0014939001/IPX0014939001.xml
- http://download.iprox.org/IPX0014939000/IPX0014939001/Protein_SummaryStat_styled.xlsx
- http://download.iprox.org/IPX0014939000/IPX0014939001/ (60 Thermo .raw headers + PD9.raw ThermoRawFileParser metadata & Sage check)
- Europe PMC REST API (PXD072547, IPX0014939000, title keywords, Shaoping Nie, Jingrui Yang)
- NCBI PubMed E-utilities (Bifidobacterium pseudolongum + Reg3g/REG3A/glucose; Yang J + Nie S 2024-2026)
- Crossref REST API (title query)
- NCBI BioProject & ENA Portal API (Nanchang University, Reg3g, Bifidobacterium pseudolongum)
- ClinicalTrials.gov API v2 & ChiCTR web search
- bioRxiv, medRxiv, ResearchSquare, GitHub, Zenodo, Figshare, OSF, PRIDE REST API, and Chinese-language academic web searches (杨婧睿, 聂少平, 假长双歧杆菌, Reg3g)

## Files

- `sandbox/PXD072547/BLOCKED.md` — this note
- `sandbox/PXD072547/PXD072547.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD072547/PXD072547.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD072547/PXD072547.sdrf.tsv` — local draft artifact, preserved for reference only

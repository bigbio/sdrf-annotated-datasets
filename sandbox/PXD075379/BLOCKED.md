# PXD075379 — BLOCKED

`PXD075379` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD075379)) is held in `sandbox/PXD075379/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

The digestion reagent/mixture required for comment[cleavage agent details] cannot be verified from any public primary source, and ms-proteomics@2.0.0 requires this column while disallowing 'not available' (allow_not_available: false; 'not applicable' is scientifically false for a bottom-up TMT peptide digest). Specifically: (1) The linked preprint (doi:10.21203/rs.3.rs-8791607/v1, HTML and 66-page PDF, still under review at Nature Communications with no peer-reviewed version) has a 'Protein extraction and digestion' section that ends at acetone washing without naming any enzyme, and its 'Tandem mass tags (TMT) proteomic quantification' section names no enzyme or search modifications; (2) Supporting Information (SupportingInformation.docm, Tables S1-S11, Figs S1-S15) and GraphicalAbstract.pdf name no enzyme; (3) Cited ref (42) (Friedrich et al., Nat. Commun. 12:3576, 2021, PMC8196151) describes an FFPE SP3 cancer workflow with a different lysis/extraction method and does not establish the protease used here; (4) ProteomeXchange XML (PXD075379.xml), iProX subproject XML (IPX0016020001.xml), and iProX public project/subproject API records (IPX0016020000 / IPX0016020001) have empty experimentprotocol, informaticsprotocol, and modification fields; (5) Deposited files (raw.rar containing 10 Thermo .raw files and all_sample.fa) contain no search configuration or preparation protocol; (6) Semi-enzymatic reanalysis of 480_FFRA23H001362-1A.raw (1,352 K and 1,084 R C-termini among 2,658 target PSMs at q <= 0.01) supports tryptic K/R specificity but cannot determine the actual digestion reagent or exclude Trypsin/Lys-C co-digestion. Additionally, no original Proteome Discoverer search configuration is deposited (comment[modification parameters], comment[precursor mass tolerance], and comment[fragment mass tolerance] are all 'not available'), and the TMT channel-to-sample map is unstated by the authors (inferred empirically from 4 of 10 fractions). Depositor confirmation or publication of the peer-reviewed Methods describing the exact digestion enzyme(s) (and ideally original search settings and TMT channel map) is required to unblock PXD075379 for datasets/.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD075379
- https://www.iprox.cn/PMD009Controller/findByProjectId.jsonp (projectId=IPX0016020000)
- https://www.iprox.cn/PMD009Controller/findBySubProjectId.jsonp (subProjectId=IPX0016020001)
- http://download.iprox.org/IPX0016020000/IPX0016020001/IPX0016020001.xml
- http://download.iprox.org/IPX0016020000/IPX0016020001/all_sample.fa
- http://download.iprox.org/IPX0016020000/IPX0016020001/raw.rar (archive listing + headers of all 10 .raw files + full header/tail inspection and semi-enzymatic/variable-mod Sage reanalyses of 480_FFRA23H001362-1A.raw)
- https://doi.org/10.21203/rs.3.rs-8791607/v1 (Research Square preprint HTML and 66-page PDF v1.pdf)
- https://assets-eu.researchsquare.com/files/rs-8791607/v1/e1414d4b32b3f64b78f0ccf6.docm (Supporting Information, Tables S1-S11, Figs S1-S15)
- https://assets-eu.researchsquare.com/files/rs-8791607/v1/2b116218ac0298fc2462f619.pdf (Graphical Abstract)
- https://api.crossref.org/works/10.21203/rs.3.rs-8791607/v1
- https://api.openalex.org/works?search=The+molecular+mechanisms+mediating+a+trade-off+between+insecticide+resistance+and+development
- https://doi.org/10.1038/s41467-021-23855-w (cited ref 42, PMC8196151)

## Files

- `sandbox/PXD075379/BLOCKED.md` — this note
- `sandbox/PXD075379/PXD075379.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD075379/PXD075379.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD075379/PXD075379.sdrf.tsv` — local draft artifact, preserved for reference only

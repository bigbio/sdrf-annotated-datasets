# PXD059703 — BLOCKED

`PXD059703` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD059703)) is held in `sandbox/PXD059703/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Two independent primary-evidence gaps prevent building a valid, fabrication-free SDRF v2.0.0 annotation without access to the paywalled Methods of Zhao et al. (2025, DOI 10.1021/acsfoodscitech.5c00014) or depositor confirmation: (1) Run-to-biological-sample identity is unresolved — no accessible public source maps MP_B2_1..3, MP_B6_1..3, and MP_B12_1..3 to physical specimens or proves whether the three runs per time point (vials G:F1..G:F9) are independent biological replicates (e.g., fermentation rooms A/B/C or separate Daqu bricks) versus split technical preparations/aliquots of a pooled specimen; asserting 9 distinct biological sources was rejected by the independent adversarial reviewer (sample_assignment, important), and emitting unresolved_specimen_* placeholder source names with omitted characteristics[biological replicate] violates SDRF v2.0.0 §9.2 / PR #8085 [P1] by fabricating independent biological sample size. (2) Required column comment[cleavage agent details] is unresolvable without fabrication — ms-proteomics@2.0.0 requires comment[cleavage agent details] and disallows both 'not available' and empty values (while 'not applicable' is factually false for this bottom-up digest with 26,732/26,852 K/R-ending precursors in Peptides.csv), yet no accessible primary source documents the bench digestion reagent (Trypsin vs Trypsin/P vs Lys-C+Trypsin co-digest) and asserting an enzyme from peptide termini alone was rejected by the independent adversarial reviewer (digestion, important). Additionally, no search parameter file or FASTA is deposited (leaving fixed/variable modification settings and tolerances unverified), and the identical nine raw files are already tracked in the community repository under alias datasets/IPX0010658000/IPX0010658000.sdrf.tsv.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD059703&outputMode=XML (ProteomeXchange XML: project description, 9 raw files, 9samples_search.zip, Orbitrap Astral MS:1003378, no protocols/enzyme/replicate map)
- https://www.iprox.cn/PMD009Controller/findByProjectId.jsonp (iProX project IPX0010658000 JSON: project metadata, no protocols)
- https://www.iprox.cn/PMD009Controller/findBySubProjectId.jsonp (iProX subproject IPX0010658001 JSON: experimentprotocol notes central position of fermentation room on days 2/6/12; informaticsprotocol/softwarename/fixedModiVal/variableModiVal/sampleVal/replicateVal/fractionVal all empty or null; quantificationMethodVal=DIA)
- http://download.iprox.org/IPX0010658000/IPX0010658001/IPX0010658001.xml (iProX subdataset XML: no digestion protocol or specimen map)
- http://download.iprox.org/IPX0010658000/IPX0010658001/9samples_search.zip (SHA-256 3a9a7fbf1146cdff14741febb2c93eeb85db83cedc9513b817956d8719cf48b8: contains only Peptides.csv and protein_merge_info.v2.xls; no search parameter file, no Spectronaut .sne/log, no FASTA)
- http://download.iprox.org/IPX0010658000/IPX0010658001/MP_B{2,6,12}_{1,2,3}.raw (all 9 Thermo RAW headers: Orbitrap Astral DIA method, HCD 25 NCE, optimized windows 380.422805-980.695655 m/z width 2.0009095, UTC timestamps 2024-07-12 09:26-10:36Z, autosampler vials G:F1..G:F9 in D:\FLX\FLX_9jiupei\, empty Comment field, no digestion or biological-specimen metadata)
- https://doi.org/10.1021/acsfoodscitech.5c00014 (Zhao et al., ACS Food Sci. Technol. 2025, 5(3):1193-1207: closed access / paywalled; checked via Crossref, OpenAlex W4407923183 [is_oa=false], Semantic Scholar [CLOSED], Unpaywall [oa_status=closed, 0 locations], PubMed [0 hits], PMC [0 hits], Europe PMC [0 hits], Figshare, GitHub, and web search; 0 open full-text copies or code repositories)
- https://ndownloader.figshare.com/files/52583739 (Supporting Information fs5c00014_si_001.pdf, SHA-256 ae75ea98b35e8a47885b0c5a5b4efcb8442b570777617445ef26298b8437495e: all 16 pages, Tables 1-5, Tables S1-S3, Figures S1-S6 inspected; shows 3 fermentation rooms A/B/C in Fig S2 and 3 proteomic points per day in Fig S3C, but provides no proteomics specimen-to-run mapping and no digestion/search protocol)
- https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1200246 (companion metagenome: 3 BioSamples D2/D6/D12 SAMN45901702-SAMN45901704; no cross-assay linkage to proteomics runs)
- https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1200247 (companion metatranscriptome: 9 BioSamples D2_1..D12_3 SAMN45901705-SAMN45901713 labeled biological replicates 1-3 collected 2024-04-17/21/27; no cross-assay linkage proving proteomic aliquot/specimen identity)
- bigbio/sdrf-annotated-datasets datasets/IPX0010658000/IPX0010658000.sdrf.tsv (commit 9079548402d123c5d8f9b6124cc8125875b658ec: existing community annotation for alias IPX0010658000; not primary evidence and lacks evidence manifest)

## Files

- `sandbox/PXD059703/BLOCKED.md` — this note
- `sandbox/PXD059703/PXD059703.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD059703/PXD059703.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD059703/PXD059703.sdrf.tsv` — local draft artifact, preserved for reference only

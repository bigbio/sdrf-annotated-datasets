# PXD060192 — BLOCKED

`PXD060192` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD060192)) is held in `sandbox/PXD060192/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Run-to-biological-sample identity (whether the triplicate LC-MS runs A1-M_1..3, A1-T_1..3, and A1-U_1..3 — 9 of the 10 deposited raw archives — derive from three independent bacterial cultures [biological replicates] or from three parallel protein extractions/digests/aliquots of a single culture [preparation-level technical replicates]) cannot be verified from any public literature, supplementary file, thesis, or repository record without depositor confirmation. Under SDRF-Proteomics v2.0.0 section 9.2, assigning distinct source names with characteristics[biological replicate] omitted formally declares each run an independent biological sample (which caused the independent adversarial review to FAIL on important finding sample_assignment / sample-mapping), while asserting characteristics[biological replicate]=1..3 or collapsing rows under a shared source name with comment[technical replicate]=1..3 would fabricate unverified biological or technical replication. Although Bruker SampleInfo.xml (TrayType='VT 54', Injections='1') and the 54-run report.pg_matrix.tsv sequence (44 distinct Slot1:2..45 positions in tray load 1 plus 10 remaining vials reloaded into Slot1:2..11 and Slot1:41 in tray load 2, explaining the Slot1:10 reuse between A1-U_1 and A1-U_3) establish that the 54 runs were acquired as single injections from 54 separately loaded autosampler vials rather than repeated LC-MS injections of one vial, no public document links those vials to independent 20 mL cultures versus split extracts/digests. In addition, the iProX deposit IPX0010955001 is severely truncated (only 10 of 54 quantified runs in report.pg_matrix.tsv have deposited .d.zip archives: all 9 early-isolate A1 runs plus 1 late-isolate A3-M_1 run, with all 44 other runs including all late TS/HU and patient D/F runs absent). Candidate for sandbox/ pending depositor confirmation from submitter Benoit Bernay (benoit.bernay@unicaen.fr), lab head Jean-Christophe Giard (jean-christophe.giard@unicaen.fr), or corresponding author Caroline Martin-Duval (caro.27950@gmail.com).

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD060192&outputMode=XML&test=no
- http://www.iprox.org/page/project.html?id=IPX0010955000
- http://www.iprox.org/page/subproject.html?id=IPX0010955001
- http://download.iprox.org/IPX0010955000/IPX0010955001/IPX0010955001.xml
- http://download.iprox.org/IPX0010955000/IPX0010955001/report.pg_matrix.tsv
- All 10 deposited Bruker .d.zip archives under http://download.iprox.org/IPX0010955000/IPX0010955001/ (analysis.tdf, SampleInfo.xml, diaSettings.diasqlite, microTOFQImpacTemAcquisition.method, hystar.method, submethods.xml)
- https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12403851/ (Martin-Duval et al., Microbiology Spectrum 2025, DOI: 10.1128/spectrum.00456-25, full text and figures)
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12403851/supplementaryFiles (spectrum.00456-25-s0001.docx including Tables S1-S6 and Figs. S1A/B-S3; spectrum.00456-25-s0002.xlsx Table S7; reviewer-comments.pdf Open Peer Review history)
- https://hal.science/hal-05203855 (HAL deposit of Martin-Duval et al. 2025)
- https://theses.hal.science/tel-05500505 (Caroline Martin-Duval PhD thesis, Universite de Rouen Normandie, 2025-11-28, 284 pages including Publication 1 and Publication 2)
- https://doi.org/10.64898/2026.07.24.740547 (Martin-Duval et al. 2026 bioRxiv follow-up multi-omics preprint; full text embedded in tel-05500505)
- https://hal.science/hal-05269377, https://hal.science/hal-04669498, https://hal.science/hal-04669531, https://hal.science/hal-04133135, https://hal.science/hal-04133141 (five HAL conference posters by Martin-Duval et al., 2023-2025)
- https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12772340/ (Bontemps-Gallo, Microbiology Spectrum 2026 commentary, DOI: 10.1128/spectrum.03381-25)
- https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7840598/ (Cottalorda et al., Frontiers in Microbiology 2021, DOI: 10.3389/fmicb.2020.611246, full text and Table 1)
- https://www.ebi.ac.uk/ena/browser/view/PRJNA656414 (ENA BioProject / BioSamples SAMN15807934-SAMN15808034)
- Zenodo, Figshare, and web search for IPX0010955001, IPX0010955000, PXD060192, 230312-Sple, and Martin-Duval proteomics repositories (no external sample sheet found)

## Files

- `sandbox/PXD060192/BLOCKED.md` — this note
- `sandbox/PXD060192/PXD060192.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD060192/PXD060192.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD060192/PXD060192.sdrf.tsv` — local draft artifact, preserved for reference only

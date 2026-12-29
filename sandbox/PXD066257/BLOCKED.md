# PXD066257 — BLOCKED

`PXD066257` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD066257)) is held in `sandbox/PXD066257/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

PXD066257 (JPST003945) is a publication-pending, non-peer-reviewed jPOST deposit whose run-to-biological-sample identity, replicate hierarchy, and iPSC donor tissue of origin cannot be established from any public source without depositor confirmation. Two irreconcilable hard blockers prevent publishing a non-fabricated SDRF into datasets/: (1) Unresolved biological-vs-technical replicate structure (Adversarial Review Finding #1 / SDRF v2.0.0 §9.2): JPST003945.0.xml assigns a single generic Sample profile (S0000008869) to all 63 .mzXML files and provides no sample sheet or design table defining the filename tokens R1-R3 and _1-_3 (or longitudinal pairing across D7 and D14, or why G2 is absent). Empirical proteinGroups-1.txt similarity does not separate same-R vs different-R runs (median detection-set Jaccard 0.7855 vs 0.7846; median Pearson r 0.6439 vs 0.6144). Keeping biological/technical replicate assignments asserts an unverified hierarchy (FAIL); omitting replicate columns while grouping into 21 source names fails coordinate uniqueness in sdrf-tools build and still asserts 21 independent biological units under SDRF v2.0.0 §9.2; assigning 63 distinct source names with omitted biological replicate would fabricate 63 independent biological samples under v2.0.0 §9.2 and is barred by the Zero Fabrication / No unresolved-source-* gate. (2) Unverifiable iPSC tissue of origin (Adversarial Review Finding #2 / sdrf-tools rules): The 9 undifferentiated iPSC runs (iPS PR5 R1_1.mzXML through iPS PR5 R3_3.mzXML) have an empty jPOST tissue field and no public provenance mapping clone PR5 to a somatic source tissue. Although Cellosaurus CVCL_QX76 (VSMUi001-D, synonym PR39) confirms the lab uses PR<n> clone names for fetal-fibroblast piPSCs, the same group also derived piPSCs from neonatal piglet testicular Sertoli cells (doi:10.1016/j.theriogenology.2018.12.033), so inferring embryo (UBERON:0000922) is unsupported (FAIL), whereas encoding not available in characteristics[organism part] triggers a mandatory BLOCKER (exit 1) in sdrf-tools rules. Additional undocumented study variables flagged in review (donor/culture disease state, DAPT dose units for D0/DAPT0/D5/D10, G1 vehicle identity, and D7/D14 time unit/reference event) likewise require depositor or future publication confirmation. Candidate for sandbox/ pending depositor confirmation or manuscript publication.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD066257&outputMode=JSON (publication pending, non-peer-reviewed, announced 2026-07-17; generic species cellular organisms and generic instrument)
- https://repository.jpostdb.org/xml/JPST003945.0.xml (single Sample profile S0000008869 for all 63 files; empty tissue, celltype, disease, note, PubMed; JPST003945.1.xml returns HTTP 404)
- ftp://ftp.jpostdb.org/JPST003945/ and https://storage.jpostdb.org/JPST003945/JPST003945_all.zip (all 127 archive members: 63 .mzXML, 63 .mgf, 1 proteinGroups-1.txt; no sample sheet, README, mqpar.xml, or vendor .wiff files)
- https://storage.jpostdb.org/JPST003945/proteinGroups-1.txt (915 Sus scrofa UniProt rows x 63 intensity columns; median Jaccard same-R 0.7855 vs diff-R 0.7846, median Pearson 0.6439 vs 0.6144)
- All 63 .mzXML headers and representative .mgf header from https://storage.jpostdb.org/JPST003945/ (all report parent .wiff under D:\A-Sasitorn/, generic Applied Biosystems instrument model, Analyst software, no sample design metadata)
- EuropePMC, PubMed, CrossRef, and web searches for PXD066257, JPST003945, exact deposit title, Sasitorn Rungarunlert, Sittiruk Roytrakul, Warunya Chakritbudsabong, Tharathip Muangthong, Jarupa Taowan, Phakhin Jantahiran, Wanatchaporn Jaroensuk, Mahidol University, TCI-ThaiJO, bioRxiv, ResearchSquare, Preprints.org, SSRN, ResearchGate (no manuscript, preprint, or thesis exists for this deposit)
- https://doi.org/10.3390/ani16172718 (PMC13565315, Animals 2026; uses VSMUi001-C for 28-day PEDV study; no proteomics, PR5, or PXD066257 link)
- https://doi.org/10.3389/fcell.2021.709286 (PMC8329718, Front Cell Dev Biol 2021; VSMUi001-A/B/C/E from fetal fibroblasts; no PR5 or PXD066257 link)
- https://doi.org/10.1016/j.scr.2017.08.005 and Cellosaurus CVCL_QX76 (VSMUi001-D, synonym PR39, from fetal fibroblasts; PR5 absent from Cellosaurus and hPSCreg)
- https://doi.org/10.1016/j.theriogenology.2018.12.033 (Theriogenology 2019; same group generated piPSCs from neonatal piglet Sertoli cells, refuting automatic embryo assumption for undocumented PR5)
- https://doi.org/10.7717/peerj.20120 (PMC12499565, PeerJ 2025; porcine induced neural stem cells on Bruker compact QTOF, explicitly linked to PXD063568, unrelated to PXD066257)

## Files

- `sandbox/PXD066257/BLOCKED.md` — this note
- `sandbox/PXD066257/PXD066257.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD066257/PXD066257.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD066257/PXD066257.sdrf.tsv` — local draft artifact, preserved for reference only

# PXD056449 — BLOCKED

`PXD056449` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD056449)) is held in `sandbox/PXD056449/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Cannot build a truthful, specification-valid ms-proteomics@2.0.0 SDRF for PXD056449 (JPST003398) without fabricating unverified metadata or bypassing a CAPTCHA gate. Specifically: (1) Required column comment[cleavage agent details] forbids 'not available' in ms-proteomics@2.0.0 (allow_not_available=false; parse_sdrf exits 1 ERROR on 'not available'), while no accession-linked digestion protocol or search parameter file exists in any public non-CAPTCHA source (publication is pending, MS:1002858; OmicsDI sample_protocol and data_protocol are empty; ProteomeXchange XML has no enzyme or protocols; jPOST FTP/ZIP holds only 75 mzXML, 75 MGF, and proteinGroups-1-Hamster.txt without search configuration; jPOST entry web UI https://repository.jpostdb.org/entry/JPST003398 is gated by Google reCAPTCHA Enterprise, which cannot be bypassed). As established by independent adversarial review, the 95.4% K/R C-terminal peptide specificity in proteinGroups-1-Hamster.txt (15,259/15,996 distinct peptides) cannot distinguish Trypsin (MS:1001251) from Trypsin/P or a Lys-C + Trypsin co-digest or verify the wet-lab protocol across all 75 runs; 'not applicable' and 'unspecific cleavage'/'no cleavage' are factually contradicted by the bottom-up peptide export; and the parent header term MS:1001044 is not a cleavage agent. (2) Biological-unit independence of the 25 numbered fecal specimen labels (NC1-5, ON1-5, ON+Mel1-5, ON+Gem1-5, ON+Mel+Gem1-5 across 25 tray positions, 3 injections each) cannot be confirmed as individual animals vs. pooled preparations vs. repeated collections without a sample sheet or depositor statement (under SDRF v2.0.0 s9.2, 25 distinct source names with omitted characteristics[biological replicate] imply 25 independent biological units). (3) Study-group codebook (disease confirmation for NC/ON, vehicle/untreated exposure for NC/ON) and fixed/variable modification search settings (MOD:01060 and MOD:00719 lack fixed/variable flags and file scope) also remain unresolved pending publication or depositor confirmation. Candidate for sandbox/ pending publication, depositor response, or human retrieval of jPOST entry protocols.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD056449&outputMode=XML (publication pending MS:1002858; no enzyme/protocols; MOD:01060 and MOD:00719 without fixed/variable flags)
- https://proteomecentral.proteomexchange.org/api/proxi/v0.1/datasets/PXD056449 (same metadata as PX XML)
- https://www.omicsdi.org/ws/dataset/jpost/PXD056449 (sample_protocol and data_protocol are empty strings)
- https://repository.jpostdb.org/entry/JPST003398 (SPA web UI gated by Google reCAPTCHA Enterprise; PROXI/JSON/TTL endpoints returned empty/404)
- https://rdfportal.org/primary/sparql and https://rdfportal.org/jpost/sparql and https://tools.jpostdb.org/proxy/sparql (no JPST003398/PXD056449 triples)
- ftp://ftp.jpostdb.org/JPST003398/ and https://storage.jpostdb.org/JPST003398/ (only 75 mzXML, 75 MGF, proteinGroups-1-Hamster.txt, and JPST003398_all.zip with those same 151 files; no vendor .d, search config, or sample sheet)
- https://storage.jpostdb.org/JPST003398/proteinGroups-1-Hamster.txt (16,494 protein groups, 16,456 Mesocricetus auratus; 15,996 distinct peptides, 15,259 K/R-terminated, 737 non-K/R; no search parameter or enzyme metadata)
- All 75 mzXML headers/MS2 scans and NC1_GB2_01_28290.mgf header (Bruker Daltonics maXis series, micrOTOFcontrol 4.0.97.4560, CID, DDA, parentFile paths 'DrSomchai KKU_Hamster feces rawfile_<group>_10Mar2023'; no digestion/protocol metadata)
- Europe PMC, PubMed, CrossRef, Zenodo, BioStudies, ENA, PRIDE, and web searches for PXD056449, JPST003398, title phrases, and Somchai Pinlaor / Sittiruk Roytrakul 2024-2026 publications (0 linked publications; PMC11139331 belongs to PXD045309/JPST002317; PMID 42966345 belongs to PXD075468/JPST004465; PMID 40329017 is a cell-culture CAF study)
- https://naivo.org/index.php/2024project/presentations/download/11/presentation (ASEAN IVO 2024 deck mentions JPST003398 on slide 23 as ongoing to deposit; no protocol, enzyme, or 5-arm fecal sample key)
- https://naivo.org/index.php/2025project/presentations/download/15/presentation and https://naivo.org/index.php/2025project/presentations/download/15/additional1 (ASEAN IVO 2025 deck cites PXD057256/JPST003438 instead of JPST003398)

## Files

- `sandbox/PXD056449/BLOCKED.md` — this note
- `sandbox/PXD056449/PXD056449.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD056449/PXD056449.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD056449/PXD056449.sdrf.tsv` — local draft artifact, preserved for reference only

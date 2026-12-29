# PXD011299 — BLOCKED

`PXD011299` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD011299)) is held in `sandbox/PXD011299/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

TMT10plex multiplexed dataset (Liu et al. 2019, Mol Cell Proteomics, PMID 30804049 / PMC6495251) with NO recoverable channel-to-sample map. The paper's Methods state 13 GIST patients with paired tumour/adjacent non-tumour tissue (3 NIH-L, 5 NIH-I, 5 NIH-H pairs), each risk group labelled in one TMT10plex set, 40 fractions, two technical-replicate runs (raw files NIH-<H|I|L>-fraction-N.raw and NIH-<H|I|L>-2-N.raw). Per-patient demographics are in Table I, but which of the 10 reporter channels (TMT126..TMT131) holds which patient's tumour or normal tissue is not stated in the Methods text, and the supplementary tables / Fig. 1A that might carry it could not be retrieved (PMC supplement downloads sit behind a proof-of-work challenge, Europe PMC reports the article as not open access, mcponline.org is Cloudflare-blocked). The deposited MaxQuant proteinGroups tables (NIH-L-proteinGroups.xlsx, NIH-L-2-proteinGroups.txt) only label channels generically as 'Reporter intensity 0..9'. In the NIH-L plex all 10 channels carry comparable signal (sum 6.4e7-1.4e8) although only 3 pairs (6 samples) are described, so the channel layout cannot even be inferred from which channels are populated; the 4 extra channels are unexplained. Assigning samples to channels (e.g. alternating tumour/normal) would be a guess, which the blocking rule forbids. No raw-file header or search-parameter file (mqpar.xml) is deposited that gives the map.

## Public Sources Checked

- /Users/yyang55/sdrf-harness/scratchpad/PXD011299/seed_hint.json
- /Users/yyang55/sdrf-harness/scratchpad/PXD011299/PXD011299.sheet.md (no methods found; 240 raw files; names NIH-{H,I,L}-fraction-N / NIH-{H,I,L}-2-N)
- /Users/yyang55/sdrf-harness/scratchpad/PXD011299/PXD011299.clinical.md (no BioSample / supplement data prefetched)
- /Users/yyang55/sdrf-harness/scratchpad/PXD011299/prefetched/ (pride.json, files.json, probe_data_list.json: 240 raw files, no search-parameter files)
- sdrf-probe lit search 'PXD011299' (0 hits) and by title (found PMC6495251)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6495251/ (full text HTML: Methods, Table I, Data Availability; no channel map in text)
- PMC supplementary files 143441_1_supp_2880xx (S1-S15, docx description of supplementary figures, pptx): download returned an anti-bot proof-of-work page, not the files
- Europe PMC fullTextXML / supplementaryFiles (HTTP 500 / 'not open access')
- https://www.mcponline.org (Cloudflare 403)
- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD011299 and PROXI API (description, 240 raw URIs, iProX IPX0001353000; no sample table)
- https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD011299 (not in PRIDE)
- iProX IPX0001353000 deposited MaxQuant tables NIH-L-proteinGroups.xlsx and NIH-L-2-proteinGroups.txt (generic 'Reporter intensity 0-9' columns only; all 10 channels populated in L)

## What Would Unblock This Dataset

The channel layout for each of the three TMT10plex sets, e.g. from the supplementary description docx / Fig. 1A of the paper, from the MaxQuant mqpar.xml, or from the authors (corresponding author Lunzhi Dai, West China Hospital).

## Files

- `sandbox/PXD011299/BLOCKED.md` — this note
- No SDRF was built (see reason above).

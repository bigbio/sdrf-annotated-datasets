# PXD007702 — BLOCKED

`PXD007702` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD007702)) is held in `sandbox/PXD007702/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

PXD007702 (jPOST JPST000316, 'Affinity purification to find Arabidopsis TSN1 and TSN2 interacting proteins') has no deposited MS raw/acquisition files. The jPOST project XML lists only four files, all Excel binary workbooks (.xlsb): 'TSN1 HeatMap.xlsb', 'TSN2 HeatMap .xlsb', 'GFP HeatMap.xlsb' (typed 'raw' in jPOST but identical 4,120,121-byte spreadsheets) and 'All result HeatMap .xlsb' (typed 'result'). There are no .raw/.d/.wiff files, no search-engine outputs or parameter files (mqpar.xml, msf, etc.), so no file can be mapped to an SDRF row (comment[data file]) and instrument, tolerances, modifications and acquisition method cannot be verified from primary evidence. The dataset has no linked publication (ProteomeXchange: 'Dataset with its publication pending'), the PRIDE API does not know the accession (it is hosted by jPOST), and the jPOST FTP directory returned no listing. Annotating would require inventing run-file identities and technical metadata, which is prohibited.

## Public Sources Checked

- /Users/yyang55/sdrf-harness/scratchpad/PXD007702/seed_hint.json
- /Users/yyang55/sdrf-harness/scratchpad/PXD007702/PXD007702.sheet.md (no Methods, no search settings, 0 run files)
- /Users/yyang55/sdrf-harness/scratchpad/PXD007702/PXD007702.clinical.md (no supplements, no BioSamples)
- /Users/yyang55/sdrf-harness/scratchpad/PXD007702/PXD007702.prefill.json and raw_files.json (0 run files)
- /Users/yyang55/sdrf-harness/scratchpad/PXD007702/PXD007702.dissociation.json (deposit lists no .raw file)
- sdrf-probe data list PXD007702 (proteomecentral_px_xml: raw_file_count 0)
- https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD007702 (accession not in PRIDE)
- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD007702&outputMode=XML&test=no (saved probed/px.xml; publication pending, hosted by jPOST)
- https://repository.jpostdb.org/xml/JPST000316.0.xml (saved probed/jpost.xml; only .xlsb files)
- ftp://ftp.jpostdb.org/JPST000316/ (empty/no listing)
- sdrf-probe lit search 'PXD007702' (0 results) and title/author keyword searches (no paper citing the accession located; candidate EMBO J 2021 PMC8447601 fetched to lit/emboj: full text does not mention PXD007702 or JPST000316, so it cannot be confirmed as the origin paper; supplement download timed out)

## Files

- `sandbox/PXD007702/BLOCKED.md` — this note
- No SDRF was built (see reason above).

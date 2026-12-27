# PXD000002 — BLOCKED

`PXD000002` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD000002)) is held in `sandbox/PXD000002/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

PXD000002 has 0 recoverable raw/acquisition files and no associated publication, so a file-level SDRF cannot be built without fabricating file names. The ProteomeXchange record (hosting repository PRIDE, announced 2012-10-03) lists no dataset files, only a legacy FTP path (ftp://ftp.pride.ebi.ac.uk/2012/03/PXD000002) that is no longer served. PRIDE Archive v2 reports 'The project accession is not in the database: PXD000002' and returns an empty file list. The description says the original spectra and the X!Tandem/k-score/OMSSA search results were hosted at proteomecluster.com (guest login), and that host no longer resolves in DNS. The record states 'Dataset with no associated published manuscript' (PRIDE:0000412), and Europe PMC searches by accession, title and authors found no origin paper, so there are no Methods or supplementary tables for enzyme, modifications, tolerances or acquisition mode. sdrf-tools build needs files.json to contain the run files, and the rules forbid guessing file names or writing the SDRF by hand. Without raw files there are also no raw headers or search-parameter files to confirm the instrument, so the only instrument evidence is the submitter-declared Thermo LTQ Velos in the ProteomeXchange XML, which cannot be verified against primary data. Sample-level facts the record does state (not enough to build an SDRF): Homo sapiens, saliva (BTO:0001202), one 36-year-old male donor, three collections (2011/07/05 label 11_296, 2011/07/28 label 11_320, 2011/10/20 label 11_407), label-free (no labelling stated), instrument Thermo LTQ Velos, and modification terms iodoacetamide derivatized residue (MOD:00397), monohydroxylated residue (MOD:00425) and acetylated residue (MOD:00394). What would unblock it: a copy of the original run files, or a PRIDE/ProteomeXchange restoration of the file list, that makes the three run file names (one per collection) recoverable.

## Public Sources Checked

- /Users/yyang55/sdrf-harness/scratchpad/PXD000002/seed_hint.json
- /Users/yyang55/sdrf-harness/scratchpad/PXD000002/PXD000002.sheet.md (no methods, no run files)
- /Users/yyang55/sdrf-harness/scratchpad/PXD000002/PXD000002.clinical.md / .clinical.json (no linked BioSamples or supplements)
- /Users/yyang55/sdrf-harness/scratchpad/PXD000002/PXD000002.prefill.json, raw_files.json, prefetched/ (0 files)
- /Users/yyang55/sdrf-harness/scratchpad/PXD000002/PXD000002.dissociation.json (no .raw file listed)
- sdrf-probe data list PXD000002 (raw_file_count 0)
- sdrf-probe lit search 'PXD000002' and by deposit title (0 results)
- https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD000002 (not in database)
- https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD000002/files (empty list)
- https://www.ebi.ac.uk/pride/ws/archive/v2/files/byProject?accession=PXD000002 (empty)
- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD000002&outputMode=XML (saved to probed/PXD000002.px.xml; metadata only, no file list, no publication)
- ftp://ftp.pride.ebi.ac.uk/2012/03/PXD000002, ftp://ftp.ebi.ac.uk/pride-archive/2012/03/PXD000002/, https://ftp.ebi.ac.uk/pride-archive/2012/03/PXD000002/ and https://ftp.ebi.ac.uk/pride/data/archive/2012/03/PXD000002/ (denied or 404)
- https://www.proteomecluster.com/ (host does not resolve)
- Europe PMC searches: accession PXD000002, title keywords, Balgley + saliva, Bioproximity + saliva, oral microbiome metaproteomics (no origin paper)

## Files

- `sandbox/PXD000002/BLOCKED.md` — this note
- No SDRF was built (see reason above).

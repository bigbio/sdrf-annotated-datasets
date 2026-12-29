# MSV000079644 — BLOCKED

`MSV000079644` ([archive record](https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000079644)) is held in `sandbox/MSV000079644/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

characteristics[organism part] cannot be resolved for any of the 12 runs, and no compliant value exists without fabrication. The runs are DDA injections of four pools of about 150 multiplexed-inhibitor-bead (MIB) eluates from 'prior unrelated diverse experiments in human cell lines' (Urisman et al. 2017, PMID 27940637). No source checked names the contributing cell lines or their tissues, so no Cellosaurus tissue of origin can be assigned. The enforced corpus rule (sdrf-tools rules, organism-part) rejects 'not available', and rejects 'not applicable' for a multicellular organism; 'multicellular organism' or a guessed tissue would be an unsupported claim. The rule's own route for this case is manual curation. Everything else needed for the SDRF (files, run-to-pool map, replicates, instrument, search settings) is resolved and drafted.

## Public Sources Checked

- https://massive.ucsd.edu/ProteoSAFe/QueryMSV?id=MSV000079644 (record and PROXI JSON)
- ftp://massive-ftp.ucsd.edu/v01/MSV000079644 (file tree; search/Pools1-4.txt; library/Pools1-4.blib downloaded but not needed beyond the search output; first 1 MiB of each of the 12 raw files)
- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD003934 (returned no content)
- https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD003934 (project not in PRIDE)
- https://doi.org/10.1074/mcp.M116.058172 (full text, PMC5294213)
- https://ars.els-cdn.com/content/image/1-s2.0-S1535947620324415-mmc1.zip (supplement: figures, legends, tables; pool members not listed)
- https://panoramaweb.org/Urisman_MIB-PRM.url (kinase Skyline document and its spectral libraries; no pool composition)
- https://escholarship.org/uc/item/36s7z46m (R. Levin dissertation; NOT read: page returned HTTP 202 with no content, PDF exceeds the fetch size limit)

## What Would Unblock This Dataset

['Depositor or authors (Urisman / Burlingame laboratory, UCSF) list the human cell lines, or tissues, that went into pools 1-4; then fill characteristics[organism part] (the column may be repeated for mixed pools) and, where supported, disease and a cell-lines template in draft/samples.tsv and rebuild.', "Or a curator decides on a corpus policy for pools of unnamed human cell lines (for example accepting 'not applicable' with a sample-matrix description)."]

## Files

- `sandbox/MSV000079644/BLOCKED.md` — this note
- No SDRF was built (see reason above).

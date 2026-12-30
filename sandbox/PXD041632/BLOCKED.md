# PXD041632: BLOCKED

Reason: no source states which sample each deposited run holds (no-sample-map); instrument and design in the paper and PRIDE contradict the file headers; no channel map for the iTRAQ-named runs.
Unblock: the submitter supplies a run-to-sample table (species, breed, material, pool, preparation, fraction, injection), the instrument and experiment for each run group, and the iTRAQ channel assignments.

No SDRF or provenance record was written.

## Sources checked
- PRIDE project record and file list (67 files; one short page).
- Paper PMID 39564716 (PMC12674427), its three supplementary workbooks (sheet names and a text scan for run names and channel ratios: no run or sample table found) and the publisher correction (PMC13107983).
- Europe PMC search for the accession (only that paper) and for related papers by the first author. The buffalo sperm-surface paper (PMC8235841) cites a different accession, PXD022114, and does not define these runs.
- Headers of the mzML and mgf files listed in the evidence manifest.

## Not checked
- The deposited pep.xml search output and the headers of the remaining runs (some requests were dropped; see the manifest).

## Schema check
The installed evidence-manifest schema rejects PXD041632.evidence.json only for the absent "artifact" and the empty "claims", as expected for a blocked record with no SDRF. The file is left as the brief specifies.

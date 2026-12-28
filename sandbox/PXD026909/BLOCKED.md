# PXD026909

## Final status: blocked (draft, do not use)
Organism part unknown for iPSC neurospheres (rules blocker). To unblock: a curation decision on organism part. No review was run.

32 rows, hiPSC-derived neurospheres: mock, ZIKV MR766, ZIKV Brazilian, DENV2.

Status: blocked, not reviewed. Files: .sdrf.tsv, .evidence.json, .validation.txt, .provenance.json.

## Caveats

- rules BLOCKER: organism part 'not available' (cell culture); needs curation.
- ZK52 is in no group of the deposited table: infection 'not available', biological replicate 1 is a placeholder.
- ZK36_R000, ZK36_R001 and ZK53B_R002 have no _HEADER.TXT in the archive (look incomplete) and are left out.
- R000 runs (HDMSE method) are included but are not in the deposited quantification table.
- Data files are .raw folders inside one 295 GB RAR. Article paywalled: infection time and MOI unknown.
- No tolerances stated, so parse_sdrf convert-openms fails on 'not available'.

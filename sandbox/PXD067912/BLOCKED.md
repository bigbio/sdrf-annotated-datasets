# PXD067912: BLOCKED (manual curation)

## Reason
No source found states the tissue or cell of origin of the iPSC line EBL.cl3. characteristics[organism part] is
therefore `not available`, which the specification allows and the sdrf-annotated-datasets curation rules block.
`sdrf-tools rules` reports this blocker as expected. The files are partial work for sandbox/, not datasets/.

All 24 raw files are annotated; nothing else is known to block the dataset. The revised files have not been re-reviewed.

## Evidence consulted
- PRIDE record, paper PMC13555414 (Methods: "wild-type EBL.cl3 iPSCs (from Sanquin ...)") and its supplement.
- Europe PMC (including preprints), BioStudies, NCBI BioSample and GEO, Cellosaurus, web search.
- Sanquin iPSC facility pages: the tested-lines table (https://www.sanquin.nl/en/professionals/products/ipsc-facility/ipsc-lines)
  and reference list name no EBL line.
- Not read: hPSCreg (unreachable), bioRxiv 246751 (HTTP 429).

The line name and provider suggest an erythroblast-derived line, but that is not stated, and erythroblasts in that
laboratory come from more than one tissue (peripheral blood, mobilized peripheral blood, cord blood).

## What would unblock it
A statement of the source material of EBL.cl3 from the paper authors, the Sanquin iPSC facility
(ipsc.facility@sanquin.nl) or a publication or registry entry naming the line. Then set organism part, rebuild and re-review.

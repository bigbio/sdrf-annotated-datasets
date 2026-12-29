# PXD012929 - blocked

Reason: spec-limitation. `sdrf-tools rules` raises a label BLOCKER on PXD012929-fluc-thermolysin.sdrf.tsv that cannot be cleared without false metadata.
Unblock: the curation rule (bigbio/sdrf-skills) needs a way to accept unlabelled runs within a SILAC study, or a maintainer accepts the exception (curator).

## Review status
All five SDRFs passed independent review (PASS in each provenance record). The whole accession is held together.

## Why the check fires
The command `sdrf-tools rules PXD012929-fluc-thermolysin.sdrf.tsv --record pride.json` (pride.json: the PRIDE project record) exits 1 with:

    BLOCKER (label): Every row says label free, but a source names a labelling reagent. [...] (record: the PRIDE record states SILAC labelling)

The PRIDE record states SILAC for the study as a whole. These 6 runs were not SILAC labelled: DnaK and DnaJ were purified from
LB-grown cells, firefly luciferase is a commercial recombinant (STAR Methods, DOI 10.1016/j.celrep.2019.06.081), and the
search has multiplicity 1 (combined.zip, summary.txt). `label free sample` is therefore correct. The reviewer judged the
blocker a false positive. The rule still fires, so the metadata is left as it is and the check is not bypassed.
The other four SDRFs have no rules finding.

## Coverage
48 of 373 deposited raw runs are in no SDRF (20180713_HF_LZ_18533 to 20180718_HF_LZ_18588, expe1-expe48 in combined.zip):
no public file gives their condition, replicate or slice grouping. The five SDRFs cover 325 runs.

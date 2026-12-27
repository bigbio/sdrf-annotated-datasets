# PXD013383: BLOCKED (biological replicate identity not established)

## Reason
The draft SDRF assigns biological replicates 1-5 from the experiment numbers of the deposited `.msf` search
results. These show five groups of files per condition, not five independent cultures. The paper (PMID
31058231) says the proteomic analyses were performed "in quintuplicates" without saying whether these are
biological or technical, and reports three independent experiments for other assays. The specification allows
leaving `characteristics[biological replicate]` out, but then each distinct source name counts as a distinct
biological sample, so the draft's ten source names would make the same unsupported claim.

## What would unblock it
A statement from the authors of which culture each gel lane came from, and which aerated group pairs with
which anaerobic group.

## Kept draft
`PXD013383.sdrf.tsv` (134 rows) with its evidence and provenance files. The file-to-group map and search
settings come from the deposited `.msf` files and passed validation. Do not use its biological replicate
values as established. Also open: fraction identifiers 14-18 of the `Clone_190_*_band_*` files are
placeholders. The agent review in the provenance record passed with these points listed as minor findings;
this entry is stricter on the replicate point.

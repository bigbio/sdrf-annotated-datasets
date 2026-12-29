# PXD038493: sandbox draft, not for datasets/

Unknown: how the three runs numbered _1/_2/_3 of each line and state (EDi028-A, EDi042-A, CS0003iCTR-n14 as iPSC and iEC; HUVEC) relate to each other. No source says whether they are independent cultures, separate differentiations, separate preparations of one culture or repeated aliquots. Separate autosampler vials and the paper counting runs as samples do not settle this.

State: characteristics[biological replicate] is "not available" in all 21 rows. Source names and run identifiers are unchanged and nothing is collapsed; the names do not assert biological independence.

Would resolve it: a statement from the authors or submitter (or a sample sheet) saying which culture or differentiation each run comes from.

Validation: parse_sdrf rejects "not available" in characteristics[biological replicate], so this file cannot sit in datasets/.

The earlier PASS review in the provenance record refers to the previous file content, not to this one.

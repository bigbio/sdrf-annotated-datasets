# PXD038133: draft, independent review not passed

The SDRF (24 runs) is complete and passes `parse_sdrf validate-sdrf`, but it failed the independent
review twice, which is the limit for this batch.

Open finding (important): `characteristics[concentration of compound]` is not an ontology term. The
specification registers `characteristics[dose]` for this property. The values themselves were confirmed.

Open finding (minor): the evidence claim on the instrument can cite the ETD reagent record that the
reviewer found at the end of raw files 001 and 014.

To unblock: rename the column to `characteristics[dose]` (registered unit form: `0.05 ug/mL`), update the
evidence manifest, and have the file reviewed again. No new information from the submitter is needed.

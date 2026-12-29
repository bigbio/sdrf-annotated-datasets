# PXD026177 annotation blocked (plasma sample identity not established)

PXD026177 holds ten top-down runs of ProteoMiner-equalized plasma proteins from the Blood Proteoform Atlas.

**Why it is blocked.** No source that could be read names the plasma donor or pool, or says whether the submitter's two replicate series (`Plasma6` and `Plasma7`) are the same starting material. `characteristics[biological replicate]` accepts only an integer or `pooled`, so every valid SDRF would assert one of these.

**Checked:**
- The article main text (doi:10.1126/science.aaz5284) and the PRIDE record do not say.
- The raw headers carry no sample or donor identifier.
- The deposited tdReport groups the ten files as `Plasma6` and `Plasma7`, each with DB (2019-10-03) and LCA (2019-10-12) fractions.
- The article supplement could not be retrieved.

**To unblock:** supplementary table S1 or the supplementary methods, or a statement from the submitters.

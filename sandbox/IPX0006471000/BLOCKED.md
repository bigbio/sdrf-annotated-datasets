# BLOCKED: IPX0006471000 (PXD042505) — novel cross-linkers have no XLMOD term

No SDRF is provided. All 63 deposited runs are cross-linking MS (pLink 2 search), so the `crosslinking`
template applies; its `comment[cross-linker]` column is required and must be an XLMOD key-value pair.

- The dataset is the methods paper for two new heterobifunctional cross-linkers, **DE1** and **OPAAZ**
  (acidic-residue targeting, "plant-and-cast" strategy).
- XLMOD has no term for either reagent (OLS XLMOD: `DE1` = 0 hits, `OPAAZ` = 0 hits). Writing an accession
  would fabricate an ontology term; a plain name fails validation (as tested on IPX0012627000).
- The deposit also mixes many distinct experiments whose sample grouping is only partially encoded in file
  names (GST-DE1 in solution, BSA +/- IAA, PCNA in vivo, 14-3-3 with hydrazine/ASPN/GLUC, compound AZ on
  cells, UB-DE1, BING-RNF111-SUMO2, mix C115), and no sample sheet is deposited.

## Unblock

XLMOD (or an accepted local reagent) identifiers for DE1 and OPAAZ, plus a sample sheet describing the
sub-experiments (protein/sample, cross-linker, replicate) behind the 63 raw files.

# BLOCKED: IPX0012627000 (PXD067693) — cross-linkers have no XLMOD term

No SDRF is provided. All deposited runs are cross-linking MS (XL-MS) searched with pFind/pQuant
(`backup_pFind.cfg`, `pQuant_cfg.txt`), so the `crosslinking` template applies. Its
`comment[cross-linker]` column is required and must be written as an XLMOD key-value pair; a plain
name fails the validator (`Value 'NT=Bis-PEG2-NHS ester' does not match required pattern`).

Evidence exhausted:

- Protocol names **Bis-PEG2-NHS ester (PEG2)** for the Orbitrap Eclipse set and **trehalose
  disuccinimidyl ester (TDS)** for the Exploris 480 set.
- XLMOD has no term for either reagent: OLS `trehalose disuccinimidyl` = 0 hits, `TDS` = 0 hits,
  `Bis-PEG2-NHS` = 0 hits. The nearest hit `BM(PEG)2` (XLMOD:02179) is a bis-maleimide, a different
  chemistry, so it must not be substituted.
- The three deposited sets also have no common cross-linker and no documented relationship:
  `CongYao_XL_20250531_01..03` (cross-linker unnamed), `Eclipse_..._PEG2_180min_Fr1..6_01..03`
  (6 fractions x 3 replicates) and `480_TDS-Fla_{1..3}_FS_{50,70}V` (3 samples x 2 FAIMS voltages).
- No open-access paper/supplement: PMID 41932310 (DOI 10.1016/j.molcel.2026.03.005) is not in Europe PMC
  full text.

Writing an XLMOD accession for PEG2/TDS would fabricate an ontology term, and omitting the crosslinking
template would misrepresent XL-MS data as plain proteomics.

## Unblock

XLMOD accessions for Bis-PEG2-NHS ester and trehalose disuccinimidyl ester (or confirmation that XLMOD
accepts a local/unregistered reagent identifier), plus which cross-linker the `CongYao_XL` runs used,
and the run→fraction/replicate map for the Eclipse and 480 sets.

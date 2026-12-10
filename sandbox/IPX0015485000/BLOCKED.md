# BLOCKED: IPX0015485000 (PXD073835) — cross-linker and run design undocumented

No SDRF is provided. The subproject contains 30 `TDS_*.raw` crosslinked runs and 16 `GLYCO_F*.raw`
glycan-enrichment runs. An XL-MS SDRF requires a controlled cross-linker term and a sample/fraction map;
neither is documented.

Evidence exhausted:

- No cross-linker is named in the iProX protocol. "TDS" in the pLink filename/raw names is not an XLMOD
  term (OLS XLMOD search: 0 hits).
- The record does not say whether the 30 TDS runs are 30 fractions of one sample, 3 replicates ×10
  fractions, or another layout; the 16 GLYCO files are likewise an unmapped fraction series.
- No matching publication was found; no informatics protocol is deposited.
- iProX says Orbitrap Exploris 240 while the protocol says Exploris 480.

## Unblock

The paper or a submitter sample sheet naming the cross-linker (e.g., DSSO/DSS/BS3) with residues and
distance, and mapping the 30 TDS + 16 GLYCO runs to samples/fractions.

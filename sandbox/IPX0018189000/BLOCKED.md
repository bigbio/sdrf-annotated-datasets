# Sandbox: IPX0018189000 (PXD080626)

24 DIA runs (Orbitrap Astral) of wild-type mouse liver before and at various time points after
70% partial hepatectomy. Instrument, acquisition, enzyme (trypsin), reagents (DTT/IAA), fixed
carbamidomethyl, organism and tissue are all annotated from the deposit.

**Blocked on the PHx design.** No artefact maps the 24 `M2536614aP1…M2536637aP1` run ids to a
time point or animal: the description and protocol describe the cohort, the subdataset XML has
only the file list, the run names carry a project code and acquisition id, and no search-parameter
file or supplementary sheet with the design is deposited. Therefore:

- `characteristics[sampling time]` and `characteristics[treatment]` are `not available`;
- there is no `factor value[...]` (the pre-/post-PHx time course cannot be encoded);
- `characteristics[biological replicate]` is numbered by run (1..24), not per condition.

The independent review returned FAIL for exactly these two design points, which is why the file is
sandbox-level. See `PXD080626.report.md`.

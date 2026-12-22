# Partial coverage: IPX0013133000 (PXD074935)

The project has three subprojects. This folder annotates the two label-free ones:

- `IPX0013133001` — five microprotein-enrichment methods x 3 replicates (15 runs, Orbitrap Exploris 480, DDA)
- `IPX0013133003` — a 45-run optimization benchmark (COF dosage, elution ACN concentration, lysis DDM, gradient time, solvent, elution mode, digestion mode), instruments read from each raw header (28 Orbitrap Fusion, 4 Orbitrap Exploris 480, 13 Q Exactive family)

**Not annotated:** `IPX0013133002`, a TMTpro-labelled ferroptosis experiment (6 fraction files). No reporter-channel → sample map is deposited and `sdrf-tools build` refuses to invent channels, so those runs are missing from the SDRFs. This is why the folder is sandbox-level rather than `datasets/`.

Instrument note: `IPX0013133003.xml` declares a single Q Exactive Plus for the whole subproject, which the raw headers contradict for 32 of the 45 runs; every `comment[instrument]` value in the optimization file is backed by the raw header except the exact Q Exactive model (Plus), which is the XML's statement for the 13 Q Exactive-family runs.

Validation: `parse_sdrf validate-sdrf` (ms-proteomics, human, cell-lines) exit 0 for both files; `sdrf-tools structure` OK; `reconcile` completes with project-scope TMT/instrument findings explained in the evidence manifests; file mapping 15/15 and 45/45. Independent adversarial review: PASS for both files.

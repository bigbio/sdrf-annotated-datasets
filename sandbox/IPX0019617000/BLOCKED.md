# IPX0019617000 (PXD084139)

BLOCKED: the group identities and the required search/digest parameters are not documented, and the
deposited report matrices cannot be read. No SDRF is provided.

- iProX: IPX0019617000 — https://www.iprox.cn/page/project.html?id=IPX0019617000
- ProteomeXchange: PXD084139 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD084139
- Organism: Homo sapiens, NCI-H1975 lung cancer cells. Instrument (PX): Orbitrap Astral.
  Acquisition: DIA (run names). Publication: pending (none).

## What the record says

PX description: "This project integrates proteomics and phosphoproteomics to compare cellular
responses to EGFR-targeting PROTAC and siRNA treatments in NCI-H1975 lung cancer cells, examining
signaling changes, replication-associated proteins, candidate adaptive responses, and
interferon-response signatures."

18 raw runs in one iProX subproject (IPX0019617001):

- 9 protein runs: `Astral_20260304_ES906_22min_DIA_proteins_{A,B,C}{1,2,3}.raw`
- 9 phospho runs: `Astral_20260304_ES906_30min_DIA_phos_{A,B,C}{1,2,3}.raw`

plus `report_pg_matrix_260205_9samples.tsv` (1.4 MB) and `20260205_phos_Report.tsv` (37.8 MB).
The iProX subproject XML declares Homo sapiens, Orbitrap Astral, and
`ModificationList: phosphorylated residue` (MOD:00696); it contains no protocol or sample-design text.

## Why blocked

1. **No publication or methods.** The record has no paper (publication pending), and no matching
   article was found describing this PROTAC/siRNA phosphoproteomics experiment.
2. **The A/B/C group identities are undefined.** It is not stated which of A, B and C is the control,
   the EGFR PROTAC arm or the siRNA arm. Assigning them from the order "PROTAC and siRNA" in the
   description would be a guess.
3. **The required `comment[cleavage agent details]` cannot be verified.** The accessible record never
   names an enzyme (the iProX XML lists only the phospho modification); the column has no
   "not available" sentinel. Search modifications/tolerances are likewise unavailable.
4. **The report matrices and raw files cannot be read.** The iProX file endpoint times out for the
   1.4 MB protein matrix and the 37.8 MB phospho report from this environment; there is no sample
   sheet or design table.

## Unblock

An author design table mapping A/B/C to control / PROTAC / siRNA for both the protein and phospho
runs, the digestion enzyme and search parameters, or the publication's Methods. Do not infer group
identity from the filename letters or the order in the description.

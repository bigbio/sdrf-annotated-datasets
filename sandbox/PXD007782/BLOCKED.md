# PXD007782: blocked, sample-to-file map not established

Fasciola hepatica extracellular vesicle (EV) surface proteins, biotin capture
(de la Torre-Escudero et al., PLoS Negl Trop Dis 2019, https://doi.org/10.1371/journal.pntd.0007087).

## Why no SDRF

The paper describes two EV sub-populations (15k and 120k), three biological replicates each,
with non-biotinylated controls in triplicate. The deposit has 11 raw files:

- `MR-E1Plus`, `MR-E1Minus`, `MR-E2Plus`, `MR-E2minus`, `MR-E3Plus`, `MR-E3minus`
- `MR-1`, `MR-2`, `MR-A-BIO`, `MR-A-NO`, `MR-B-Pooled`

No source says which files are 15k or 120k EVs, what `MR-1`, `MR-2` and `MR-B-Pooled` are,
or what Plus/Minus, BIO/NO and E stand for.

## Sources tried

- PRIDE project record and file list.
- Paper full text and S1 Table (PMC6355031). S1 Table has per-replicate values for 15k_1..3 and
  120k_1..3 but no raw file names.
- Deposited mzIdentML files (all 11): each names only its MGF file. They use `maker-*`/`augustus-*`
  gene-model names, while S1 Table uses `BN1106_*` accessions, so per-run identifications could not
  be joined to S1 Table. The WormBase ParaSite protein FASTA host (ftp.ebi.ac.uk) is not allowed by
  the session network policy.
- Raw headers of all 11 files.

## Conflict a maintainer should know

PRIDE and the paper give the instrument as TripleTOF 5600. All 11 raw headers give
Thermo **Orbitrap Velos Pro** (CID MS2). Acquisition dates also form three groups: `MR-1`, `MR-2`
on 2015-01-24; `MR-A-NO`, `MR-A-BIO`, `MR-B-Pooled` on 2015-05-15/16; the `E` files on
2017-03-29/30, with a different gradient method (140 min run).

## What would unblock it

A run list from the submitters (file name, EV sub-population, replicate, biotinylated or control),
and confirmation of the instrument.

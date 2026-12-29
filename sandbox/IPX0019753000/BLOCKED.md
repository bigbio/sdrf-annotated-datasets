# BLOCKED: IPX0019753000 (PXD084443) — duplicate run names and undefined groups

No SDRF is provided. Several raw names appear twice and the group tokens are not defined.

## What the deposit contains

- 24 raw entries across two subprojects, with duplicated names (for example `CD1_18122024_01.raw`, `CD14_18122024_01.raw`, `PD14_18122024_01.raw`, each listed twice).
- Description: peptide-based immersion immunisation in aquaculture; PX XML Orbitrap Fusion; no publication id and no sample sheet.

## Why no SDRF

The duplicated names make it impossible to tell whether they are separate acquisitions (and how they differ) or repeated entries, and the CD1/CD14/PD14 tokens are not defined (antigen/peptide groups? time points?), so neither rows nor a factor can be built honestly.

## Unblock

A run list with unique file names, the meaning of the CD1/CD14/PD14 groups, and the replicate design.

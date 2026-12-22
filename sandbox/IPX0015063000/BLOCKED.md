# BLOCKED: IPX0015063000 (PXD072897) — sandbox draft, group map missing

This folder holds a draft SDRF for the TB-progression plasma proteomics cohort. It passes
`parse_sdrf validate-sdrf`, `sdrf-tools structure`, `check --offline`, `score` 91/100, `convert-openms`
and independent adversarial review, but it must not be promoted to `datasets/` until the sample-to-group
map is obtained.

## Why

The publication (PMID 41669692, DOI 10.3389/fmicb.2025.1746190) defines three groups in 60 participants:

- G0 IGRA-negative controls (n=20)
- G1 IGRA-positive non-progressors (n=19)
- G2 IGRA-positive progressors (n=21)

The deposit has exactly 60 raw files (`HY-JHF-20240201-{665,886,907,956,1061,1071,NL03..NL56}`), but no
deposited file, subproject field (`subgroupsInfo` empty; `sampleControlVal` gives cohort sizes only) or
supplementary table maps sample IDs to those groups.

The SDRF therefore annotates all 60 runs with verified metadata (Homo sapiens plasma; albumin/IgG
depletion; Orbitrap Exploris 480; DIA `HY_HR-MS1-DIA_45wins`, MS1 400-1200 @120k with FAIMS CV -40/-60,
DIA 300-2000 @30k, HCE 32%; Spectronaut 18 with a Proteome Discoverer 2.4 DDA library), leaves
`disease`/`treatment` = `not available`, and declares no factor value.

## Unblock

A submission table mapping raw sample IDs to G0/G1/G2 (or the Spectronaut sample annotation). Then the
factor value can be added and the file moved to `datasets/`.

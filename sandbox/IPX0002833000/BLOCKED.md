# BLOCKED: PXD024269 / IPX0002833000 — sandbox draft, do not promote yet

Work-in-progress SDRFs for PXD024269 (iProX IPX0002833000): DIA proteomics of *Nelumbo nucifera*
receptacles at five floral developmental stages (Sun Y et al., Int J Mol Sci 2021; PMID 34361015;
PMC8347412, open access).

## Files

| file | content | shape |
|---|---|---|
| `PXD024269-dia.sdrf.tsv` | 15 DIA samples (5 stages x 3 replicates) | 15 rows x 36 columns |
| `PXD024269-dda-library.sdrf.tsv` | 10 pooled-sample high-pH RP DDA library fractions (F1-F10) | 10 rows x 31 columns |

## Verified from the paper

- Five sequential floral developmental stages, three biological replicates each (15 DIA samples).
- Receptacle tissue (BTO:0001186); cultivar 'E Zilian 1'; Q Exactive HF.
- DIA: 350-1500 m/z, 40 continuous windows, HCD, MS/MS 30k.
- DDA library: all samples mixed equally, high-pH RP, 10 fractions; MaxQuant (Carbamidomethyl C
  fixed; Oxidation M, Acetyl N-term variable; Trypsin).
- Every `comment[data file]` matches a deposited raw name verbatim.

## Blocked / unverified

1. **Stage -> file mapping**: the 15 samples (P1807310001-0015) are assigned to stages 1-5 in
   sequential blocks of three by file number. The paper defines the stages and n=3 but gives no
   per-file map, and the deposit exposes only file names. This is the decisive open item.
2. **`stage 1`..`stage 5` are not EFO terms** (the plants template validates developmental stage
   against EFO), so parse_sdrf emits warnings. The five periods are the study's custom stages
   (Table S9).
3. **MaxQuant mass tolerances** are not stated; both are `not available`.

## Independent review

Two fresh reviews both **FAIL** (no blockers; important: inferred stage/replicate mapping, non-EFO
stage values, and the earlier organism-part choice). The organism part has since been corrected to
`receptacle` (BTO:0001186); the stage mapping remains unverified. Spec, ontology, file mapping and
deterministic validation passed.

## What would unblock

A sample sheet or search output mapping P1807310001-0015 to stage and replicate (e.g. iProX project
metadata, MaxQuant `mqpar.xml` experiment names, or the submitter's design table). Then the stage
factor can be corrected, re-validated, re-reviewed and promoted to `datasets/IPX0002833000/`.

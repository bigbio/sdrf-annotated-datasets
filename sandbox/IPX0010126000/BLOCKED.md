# BLOCKED: PXD057518 / IPX0010126000 — sandbox draft, do not promote yet

Plasma proteomics of high-altitude settlers (GPB 2025; PMID 40198259; PMC12417084, open access).

## File

`PXD057518.sdrf.tsv` — 32 rows x 31 columns (32 PRM runs, sample IDs H577..H987).

## What this dataset is

The deposited 32 `.raw` files are the paper's **PRM validation cohort** (32 individuals; PX
description: 16 with abnormal CK-MB + 16 with normal CK-MB). The DIA discovery cohort (134
samples: 30 P_N + 73 H_N + 31 H_A) is not in this deposit.

## Verified

- *Homo sapiens*, blood plasma; PRM targeted validation; trypsin, DTT/IAA (paper Methods).
- Every `comment[data file]` matches a deposited raw name (32/32); `Target_protein_abundance.csv`
  and `PRM.fasta` are search/target files.
- The deposited target CSV has the same 32 sample IDs but no group column.

## Blocked / unverified

1. **CK-MB group mapping**: no accessible table maps the 32 H### IDs to the 16 abnormal vs 16
   normal CK-MB groups. Supplemental Table S1 covers the 134-sample DIA cohort; Table S4 lists those
   134 samples, not the 32 PRM samples.
2. **Instrument**: the paper describes the plasma LC-MS/MS on a Q Exactive; the PX record declares
   Orbitrap Exploris 480. The record value is used and the discrepancy is noted.
3. The current draft still has review-flagged issues to fix before promotion: `characteristics[group]`
   is not a registered column (the study variable should be a `factor value[...]`), the human template
   does not define `strain or breed`, biological replicates should be 1-32 rather than all 1, and
   `dissociation method = HCD` is not stated in the paper (should be `not available`).
4. PRM modifications and mass tolerances are not stated.

## Independent review

FAIL (no blocker; 5 important: unregistered `group` column, out-of-scope `strain`, collapsed
replicates, no factor value, unsupported HCD). Spec, ontology, file mapping and deterministic
validation passed (score 94/100).

## What would unblock

The PRM cohort's clinical table (sample ID -> CK-MB abnormal/normal), or the PRM search/settings
output. Then encode the group as `factor value[group]`, fix the replicate/individual fields, correct
the instrument and dissociation, re-validate, re-review and promote to `datasets/IPX0010126000/`.

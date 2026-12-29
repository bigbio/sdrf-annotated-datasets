# BLOCKED: PXD075686 — Three E16.5 runs have unresolved tissue-identity conflicts

This 180-row draft SDRF is staged in `sandbox/PXD075686/` pending depositor confirmation (per PR #8646 review) so that unresolved tissue assignments are not exposed as canonical `factor value[organism part]` labels in `datasets/`.

## Conflicting runs (3 of 180)

In all three cases, the deposited DIA-NN protein matrix (`E12_E16.pg_matrix.tsv`) and/or embedded Bruker acquisition sample IDs contradict the deposited tissue filename labels:

1. **`E16_5_face_4`** (`AGSL_MA_2401_E4_face_Slot1-41_1_11329.d.zip`, acquisition sample ID `AGSL_MA_2401_E4_limbs`): protein profile correlates 0.96 with E16.5 limb vs 0.44 with E16.5 face (likely swap with `E16_5_limbs_4`).
2. **`E16_5_limbs_4`** (`AGSL_MA_2401_E4_limb_Slot1-38_1_11340.d.zip`, acquisition sample ID `AGSL_MA_2401_E4_tail`): protein profile correlates 0.92 with E16.5 face vs 0.49 with E16.5 limb (likely swap with `E16_5_face_4`).
3. **`E16_5_heart_3`** (`AGSL_MA_2401_E3_heart_Slot1-29_1_11317.d.zip`, acquisition sample ID `AGSL_MA_2401_E3_heart`): cardiac markers Myl7 and Nppa are not detected and Myh6/Tnnt2 are ~20–70-fold lower than the other E16.5 hearts.

## Why staged in `sandbox/`

- Retaining the deposited tissue labels in `datasets/` exposes unresolved tissue assignments in `characteristics[organism part]` and `factor value[organism part]`.
- Replacing the 3 rows with `not available` fails `sdrf-tools rules` (`organism-part` BLOCKER) and repository `parse_sdrf` validation.
- Swapping tissue labels based on marker correlations alone without depositor confirmation would fabricate ground truth.

## Unblock / promotion to `datasets/`

Depositor confirmation of the true dissected tissue identity for `AGSL_MA_2401_E4_face_Slot1-41_1_11329.d.zip`, `AGSL_MA_2401_E4_limb_Slot1-38_1_11340.d.zip`, and `AGSL_MA_2401_E3_heart_Slot1-29_1_11317.d.zip` (or explicit instruction to exclude those runs). Once confirmed, update the 3 rows, re-validate, and promote via `git mv sandbox/PXD075686 datasets/PXD075686`.

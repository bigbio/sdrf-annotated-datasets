# PXD017381: not ready for datasets/

Failed review twice; the last finding is one wrong rule category in the manifest.

## Latest review of PXD017381 (FAIL)
SDRF values, file mapping and design agree with the deposit and paper. One blocking item under the review contract: the evidence manifest records the modification-parameter conflict under the wrong precedence rule.

- **important** (evidence claim c28 (comment[modification parameters], all 228 rows)): The conflict uses rule 'acquisition'. Modification parameters are search settings, so the rule must be 'search'. The SDRF values are correct. Correction: set conflict.rule to 'search'.


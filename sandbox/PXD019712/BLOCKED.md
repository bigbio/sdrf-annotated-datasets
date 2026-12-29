# PXD019712: failed review

Reason: failed-review. Both review rounds of PXD019712.sdrf.tsv ended in FAIL. After the second, the file omits sourced values for runs CalCurv000052-060: donor YG25 (with demographics, disease and specimen type) and the cardiac troponin I level of each run.
Unblock: restore those values from the supplementary material (SI figure on the dilution series and its Source Data), then run a new independent review.

History
- First review: FAIL. It found no source tying CalCurv000052-060 to a donor.
- Repair: donor, demographic, disease and specimen-type values set to "not available".
- Second review: FAIL. A supplementary slide (deck "Supplementary Figure 25", published SI Figure 26) names these files, and its intensities match Source Data "Supp Fig. 26c" (donor YG25, healthy donor heart). Levels for 052 to 060: 3.1, 1.55, 0.775, 0.31, 0.155, 0.062, 0.031, 0.0155, 0.0062 ng/mL.

PXD019712-synthetic.sdrf.tsv passed review. It is kept here with the main file, which is one dataset.
The drafts, evidence manifests, provenance records and review reports keep the full findings.

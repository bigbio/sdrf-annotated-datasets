# PXD027626: sandbox draft, not for datasets/

Unknown: For the 15 pull-down runs no source gives n or says whether the numbered pull-downs are independent. The paper describes one purified membrane lysate of one commercial donor line, 20 ug used per sample; its n = 6 per group statement is for phosphoproteomics.

State: characteristics[biological replicate]. PXD027626.sdrf.tsv: 15 of 39 rows set to "not available"; 24 phosphoproteomics rows (HuCFb_phospho_CT_1-6 and HuCFb_phospho_ECM1_1-6, two runs each) keep their IDs 1-6, supported by the paper (n = 6 per group). Source names and all other cells are unchanged and nothing is collapsed; numbered source names do not assert biological independence.

Read: Full text of PMC10774582 and its supplement mmc1.pdf (methods, Supplemental Table 14). This is later than, and supersedes, the manifest note that the supplement could not be retrieved.

Would resolve it: A statement from the authors or submitter (or a sample sheet) saying whether each numbered pull-down is a separate preparation (culture, lysate, pull-down reaction) or a repeat from shared material.

Validation: parse_sdrf rejects "not available" in characteristics[biological replicate], so this file cannot sit in datasets/.

Any earlier PASS review in the provenance record covers the previous content, not this one.

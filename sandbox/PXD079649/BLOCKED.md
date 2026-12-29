# PXD079649: held in sandbox (failed second independent review)

## Reason
The annotation failed review twice. The first review found ion polarity missing; that was repaired. The second review left these open findings, all on one export file or in the evidence manifest:

1. `DDMtoDDAHCl_AmtB_HCD200V.raw` (a Qual Browser export): the manifest says the collision-energy trailer value was not readable. It is readable: `HCD Energy` is blank, `HCD Energy eV` is 0.0, `Extended Trapping` is 200.0, MS level 1. The 200 eV value needs this recorded as an unresolved conflict and listed as an uncertainty.
2. Same file: `comment[ms1 resolution]` is `not available`, but the trailer reads 17500 and the protocol states 17,500. It should be `17500 at 200m/z`.
3. The MurJ organism conflict (`Staphylococcus aureus` from the run name against `Escherichia coli` in the PRIDE record) is marked `resolved` and should be `unresolved`.

Minor: the DDAHCl file does name the instrument (Q Exactive UHMR), and the 24 original acquisitions record MS level 2, so "full-scan" in the manifest limitations is inaccurate.

The linked paper (DOI 10.1038/s41467-026-81116-0) could not be read (HTTP 503), so detergent structures, constructs and source organisms are not checked against it.

## What would unblock it
Apply the three corrections above to the SDRF and evidence manifest, record them with `sdrf-tools provenance append`, and obtain a passing independent review. Reading the paper would also settle the MurJ organism.

## Verified by review
The 25 rows map one to one to the 25 deposited raw files. Instrument, dates, collision energy, resolution and scan polarity agree with the raw files apart from the points above.

# PXD047204: sandbox (IP analysis failed the second independent review)

## Status
- `PXD047204-phospho.sdrf.tsv` (in vitro APC/C phosphorylation, 34 runs): second independent review PASS.
- `PXD047204-ip.sdrf.tsv` (anti-APC3 IP from HeLa, 6 runs): second independent review FAIL. No further repair was made.

The dataset stays in sandbox because not all 40 runs are covered by a passing SDRF.

## Reason (IP file, important finding)
Lys-C is missing from `comment[cleavage agent details]`. The deposited `proteinGroup_IP.txt` (in `search.zip`) has Lys-C contaminant peptides (`CON__P15636`), detected in WT_2, WT_3, M_1 and the three parental controls, besides porcine trypsin in all six runs. The evidence manifest's statement that no source names an enzyme is therefore incomplete.

## What would unblock it
Add `NT=Lys-C;AC=MS:1001309` as a second cleavage agent column in the IP file, cite both contaminant rows, revise claims c18 and c32 with the limitation and uncertainty, and run a new independent review.

## Open minor findings
- IP: Carbamidomethyl and Acetyl rest on the paper's description of an IP run that the manifest says is not these files; add this to limitations.
- Phospho: the source names ending in `_reinjection` for APC_8 and APC_13 read as reinjections of those samples; both runs came from vial position C1, shared with the four no-kinase control runs, and their treatment is `not available`.
- Phospho: conflict observations c31-c33 attribute "not available" and purification 3 to the raw files, whose headers state only vial position, method and time.
- Phospho: the paper's 45 min gradient against the observed 150, 80 and 90 min is noted only in limitations.

# PXD013143: SDRF built, two independent reviews failed

The SDRF, evidence manifest and provenance record are in this folder. Campaign rule: two failed review rounds go to `sandbox/`.

## Round 1 (fixed)
- One run (`BEL-7402_YAP-IP_2`) carried modifications copied from the other runs; its own search lists none.
- The YAP and TFCP2 overexpression plasmids were not recorded.

## Round 2 (open)
No SDRF value was contradicted. The open finding is in the evidence manifest: the `organism part` and `disease`
conflicts use rule `correction`; they should use rule `sample`, status `unresolved`, with the HeLa contamination
fact and its source in the note and the paper's "liver cancer" among the observations.

Minor: `ancestry category` absent; `cell line authentication` holds a contamination statement; the blank runs carry
BEL-7402 metadata no source states (their searches show mostly keratin); `CVCL_5492` should cite an independent
source (PMC12616621); the blank observation belongs in the limitations.

## Needs a maintainer decision
BEL-7402 is reported as HeLa-contaminated, so the SDRF annotates HeLa identity (cervical adenocarcinoma, uterine
cervix) although the authors present it as a liver cancer line. PXD011812 in this repository labels it as HCC.

## What would unblock it
The manifest fix above, a fresh independent review, and a move to `datasets/PXD013143/`.

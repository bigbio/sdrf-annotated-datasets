# PXD016030 / IPX0001823000 - BLOCKED

**Project:** Peptidomic Analysis Reveals Potential Contribution of the Placenta to Preeclampsia.
**Subproject IPX0001823001:** "Peptidomic Analysis" (Homo sapiens, placenta BTO:0001078, TripleTOF 5600, 6-plex iTRAQ).

## What the deposit contains
- Eight LC-MS fractions `PR1_18100004_peptide_6iTRAQ_002_f1.wiff` ... `_f8.wiff` (each with its `.wiff.scan`).
- One ProteinPilot result `20181027_001_6ITRAQ_PR118100004_f.xml`.
- Protocol: comparative peptidomics of placental peptides from normal and preeclamptic pregnancies, 6-plex iTRAQ, ProteinPilot 4.5 ratio calculation.

## Why no SDRF is proposed
The eight files are fractions of a single 6-plex iTRAQ experiment, not eight samples. The deposit does not give the iTRAQ channel-to-sample map: it is not stated which of the six reporter channels (114-117/118-121, or the 6-plex 113-118 set) holds normal placenta versus preeclamptic placenta, nor how many biological replicates of each group are multiplexed, nor whether all six channels are used.

An SDRF would need one row per channel per fraction with `comment[label]` naming the actual iTRAQ reagent and the disease group assigned to that channel. Neither the plex chemistry details nor the channel map is present, and the samples are pooled into one labelling experiment so run names carry no group information.

## What would unblock it
The iTRAQ design: plex size, reagent kit, channel -> (normal / preeclampsia, patient/replicate) assignment, and confirmation that f1-f8 are fractions of that single labelled pool.

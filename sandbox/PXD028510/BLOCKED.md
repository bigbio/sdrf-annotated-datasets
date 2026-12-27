# PXD028510: not ready, second independent review failed

PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD028510

The SDRF here (156 rows, one per deposited `.d` run) passes `parse_sdrf validate-sdrf`, but two independent
reviews failed it, so it has no approval. The first round's findings were repaired. One finding of the second
round is open.

## Open finding: isotope-labelled peptide standards are not recorded

48 rows (`UPS_pure_*`, `UPS_concentrated`, `Ecoli_fixed_1x` to `Ecoli_fixed_16x`) record only `CN=UPS1` in
`characteristics[spiked compound]`, with `comment[targeted technique]` = `not available`.

- UPS1 is an unlabelled protein mix, but the `UPS_light_heavy` methods monitor many targets at the heavy mass only.
- The reviewer read the raw signal (`MSScan.bin`): heavy targets such as HPAENGK (m/z 380.695), FGLSVGHHLGK
  (m/z 386.888) and LTNYSVTDLNVQR (m/z 765.405) rise with the dilution level.
- The deposited `UPS_transition_list.sky` has heavy precursor peak areas, and the PRIDE data processing text
  describes quantification against labelled standards.

## What would unblock it

Record the labelled peptide mixture for these rows (keeping UPS1 for the light targets), set
`comment[targeted technique]` to match, update the evidence claims and limitations, check `sdrf-tools rules`
again (heavy `Label:` modifications raised a blocker on label-free rows), and pass a fresh review.
The `UPS_light` runs monitor light masses only, so they do not show whether heavy peptides are present.

## Other points recorded in the evidence manifest

- Acquisition methods state an Agilent 6495A; every `Devices.xml` says 6410A.
- The figshare result workbooks were not reachable, so spiked amounts are not stated.

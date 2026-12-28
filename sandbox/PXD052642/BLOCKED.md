# PXD052642: draft, review not passed

MALDI mass spectrometry imaging of 12 sections of the human triple-negative breast cancer xenograft TM01278
(vehicle, doxorubicin, LXG6403, combination; 3 tumors each).

The draft passes `parse_sdrf validate-sdrf`, but failed two independent review rounds. Round 1 asked for the age and
sex of the patient (now filled in from the model page). Round 2 left two findings on the SDRF:

- `characteristics[host animal]` is not a registered column. Suggested: `characteristics[host subject id]` (PRIDE:0000680), same values.
- `comment[on-tissue digestion enzyme]` is not a registered column. Suggested: `comment[cleavage agent details]`, or drop it.
  PSI-MS has no term for collagenase type III.

Two smaller findings concern the evidence manifest (`conflict` for the analyzer, mention of `identifiedPeptides.Data`).
The reviewer found the sample map, the groups and the acquisition values supported.

Note for reuse: the paper and PRIDE describe a scimaX FT-ICR. All 12 deposited raw files were written by a timsTOF fleX.

To unblock: rename the two columns, complete the manifest, get a new independent review, move the folder to `datasets/`.

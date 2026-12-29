# PXD006025: blocked (failed-review)

Hickory graft unions, D7 against D0, TMT 6-plex kit with two channels used, 18 high-pH fractions (108 rows).

The SDRF validates, and the third independent review found no wrong value in it: channel map (Figure 1A), files, headers and ontology terms were confirmed. The review still failed because of the evidence manifest:

- The conflict on `comment[precursor mass tolerance]` (PRIDE 10 ppm, paper 0.02 Da) was marked resolved; it is now unresolved. Figure 1C of the paper excludes 0.02 Da, but no deposited file confirms 10 ppm.
- `characteristics[pooled sample]` of the D7 channel is an inference and is now listed under `uncertainties`.

Unblock: both points are corrected, but the corrected manifest has not been reviewed. One more independent review that passes is enough to move the folder to `datasets/`.

# PXD006025: blocked (failed-review)

Hickory graft unions, D7 against D0, TMT 6-plex kit with two channels used, 18 high-pH fractions (108 rows).

The SDRF validates, and the reviewers confirmed the channel map (Figure 1A), the files, the other header values and the ontology terms. One finding of the last review is open:

- `comment[collision energy]` (important), all 108 rows: the runs used stepped HCD. The method embedded in all 18 raw files has `NCE 28.0` and `Stepped NCE 10.0 %` (`Stepped_HCD_factors` 0.9, 1, 1.1); the scan filter and the paper give only the centre value. Correction: `25.2 NCE;28 NCE;30.8 NCE`, and cite the embedded method in the manifest.

Not settled by any source, and recorded as such: precursor tolerance (PRIDE 10 ppm, paper 0.02 Da, which Figure 1C excludes) and whether the D7 channel is a pool.

Unblock: apply the correction and have the result reviewed once more.

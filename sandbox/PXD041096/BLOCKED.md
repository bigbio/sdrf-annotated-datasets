# PXD041096: BLOCKED

`PXD041096` is in `sandbox/PXD041096/` because the sources contradict each other on one sample of the TurboID-SCAPER experiment. The SDRF files are drafts and not ready for `datasets/`.

## Why it is blocked

**The SCAPER mutant of sample 8A (channel TMT133C) is not certain.** The deposited sample sheet contradicts itself.

- The description of 8A in the sheet is TurboID-FLAG-SCAPER R907E/K910E.
- The plasmid of 8A in the same sheet is pMH615. Sample 8B (R934A/R941A) has the same plasmid. The R907E/K910E samples 7A and 7B have another plasmid, pMH614.

This affects 5 of the 90 rows of `PXD041096-SCAPER.sdrf.tsv` (one channel in five fractions), in the genetic modification, the bait and the factor value.

## What the data suggest

- The deposited protein table names the columns of 8A and 8B `615_1` and `615_2`, as two replicates of one construct.
- The protein intensities of 8A and 8B are more similar to each other than to those of any other sample (r = 0.68).

So 8A is probably R934A/R941A, and the draft has this value. The authors have not confirmed it.

## What is not blocked

- `PXD041096-TTC5.sdrf.tsv` (TurboID-TTC5 experiment) has no known problem in the sample assignment.
- Both files pass `parse_sdrf validate-sdrf` and an independent review.

## Other open points

- The mass tolerances are `not available` in both files. The paper says only that MaxQuant used default values.
- The text on the TTC5 experiment does not give the sites or the fixed role of TMTpro. The draft takes them from the reagent and from the search text on the SCAPER experiment.

## What would unblock it

A confirmation from the authors of the construct in sample 8A (TMT133C): R907E/K910E or R934A/R941A.

## Sources

- PRIDE record PXD041096, its two sample sheets, two protein tables and nine raw file headers
- The publication and its supplementary tables, as listed in the evidence manifests

## Files

- `PXD041096-SCAPER.sdrf.tsv`: draft, 90 rows
- `PXD041096-TTC5.sdrf.tsv`: draft, 56 rows
- `*.evidence.json`, `*.provenance.json`: evidence manifests and provenance records
- `BLOCKED.md`: this note

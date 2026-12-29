# PXD016358 - BLOCKED

**Project:** miR-29a antagomir in adult mouse visual cortex (EMBO Rep 2020, PMC7645255)
**Reason:** failed the second review: `comment[ms2 scan range]` contradicts the raw files in both SDRFs. The SDRFs in this folder are drafts and must not be used until this is fixed.

## Files

- `PXD016358.sdrf.tsv`: 20 label-free DIA runs
- `PXD016358-dda.sdrf.tsv`: 4 DDA library runs

Both pass the specification check with warnings.

## Also open

- Which hemisphere was injected (sample codes D or S) is not stated; `characteristics[treatment]` is "not available"
- PRIDE says the DDA runs are pools; file names and paper indicate single samples
- The paper gives 30% collision energy; raw headers give stepped 25.5/27/30 (DIA) and 27 (DDA)
- Sex, age and search tolerances are not annotated; supplementary files were not read

## What would unblock it

Correct or remove `comment[ms2 scan range]` against the raw headers in both SDRFs, then a new review. The authors should confirm the injected hemisphere.

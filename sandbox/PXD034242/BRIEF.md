# PXD034242 — under repair
`PXD034242.sdrf.tsv` is held in `sandbox/` because it does not pass the repository review gate.
## Blocker
15 `instrument_cannot_write_data_file` defects. The deposit declares a Bruker maXis (corrected here from the `timsTOF Pro` our annotation first carried), but its vendor files are named `1_WSLc1_Slot1-28_1_1843.RAW.zip`, and the gate's instrument-to-extension table expects a Bruker instrument to write `.d`. The alternative — pointing `comment[data file]` at the deposited `.mgf` peak lists — would trade a blocking defect for an advisory one while making the sheet reference processed files instead of acquisitions.
## What would resolve it
Either evidence from the submitter or publication naming the missing dimension, or a gate/template change that accommodates the design described above. The annotation is otherwise complete and passes `parse_sdrf validate-sdrf`.

# PXD029159

Status: draft SDRF, not ready for `datasets/`. It passes `parse_sdrf validate-sdrf`, but failed two
independent reviews.

Open finding of the second review:

- `characteristics[sample type]` says `study sample` for the six water eluates (`*_Ctrl.raw`). PRIDE,
  the paper and Table S1 call them the control of the CoA pull-down. The review asks for a control
  term, best `negative control` (PRIDE:0000905). It notes that the term is defined as holding no
  analyte, while these eluates come from the same lysates as the CoA eluates.
- Minor: the evidence manifest calls the raw header times UTC. They are probably local time (CEST).

The findings of the first review (biological replicate of pooled samples, sources of the search
settings, acquisition dates) are fixed.

To unblock: settle the sample type of the six rows, correct the claim on the acquisition date, and
pass a new independent review. Then remove `blockers` and move the folder to `datasets/`.

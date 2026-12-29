# PXD071028: BLOCKED (IP file labels appear exchanged; submitter confirmation needed)

## Reason

The deposited file names and the protein content of the files disagree. Two independent reviews failed the
annotation; the second found the IP correction below not fit to publish without the submitters.

**IP runs (ID2315 S04-S06, named Control-FLAG-IP, and S07-S09, named ANS-IgG).** The SDRF here treats S04-S06 as
anisomycin IgG and S07-S09 as untreated anti-FLAG.

- For the exchange (Dataset EV1): UFL1, DDRGK1, CDK5RAP3 and UBA5 are enriched only in S07-S12; MRPL37 is about
  0.2 million area in S01-S06 and 140-200 million in S07-S12; the S01-S03 to S04-S06 difference follows the
  anisomycin response of the pellet inputs (r = 0.44 over 1045 proteins, -0.10 for S07-S09).
- Against it: file names, the search study groups and the paper's comparisons all use the deposited labels, and
  whole-profile correlation groups S04-S06 with the anti-FLAG files and S07-S09 with the IgG files.

Neither labelling should be taken as confirmed.

**Input runs (ID2317).** Files named `Lysate` (S01-S06) are recorded as ribosomal pellet and files named `Pellet`
(S07-S12) as lysate. The deposited search study definition and the per-file peptide profiles support this; the
submitters have not confirmed it.

## What would unblock it

The submitters' confirmation of the condition of every ID2315 and ID2317 file.

## The files here

`PXD071028.sdrf.tsv` (24 rows) uses the content-based assignments above; `parse_sdrf validate-sdrf` passes with
warnings. Before promotion, also mark the `ip-s04-*` and `ip-s07-*` conflicts in the evidence manifest as
`unresolved` (they read `resolved`), add source name, sample type, concentration and duration to its
uncertainties, and state the counter-evidence in its limitations.

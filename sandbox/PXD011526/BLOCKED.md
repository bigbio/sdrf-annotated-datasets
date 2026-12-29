# PXD011526: BLOCKED (draft kept, sandbox at most)

## Reason
`sdrf-tools rules` reports a blocker on all 27 rows: `characteristics[organism part]`. The study analyses standard
proteins (horse myoglobin, thymosin beta4, bradykinin) and no readable source states their origin (tissue, vendor,
synthetic or recombinant). `not available`, `not applicable` and `multicellular organism` are either blocked by the
rule or unsupported. `material type = synthetic` would make `not applicable` pass, but it is not evidenced.

## What would unblock it
- The Methods section of 10.1021/acs.jproteome.8b00896 (paywalled) naming the standards' source, or
- a maintainer decision on how purified or commercial protein standards are recorded.

Everything else is in place: all 27 raw files are annotated in PXD011526.sdrf.tsv, which validates.

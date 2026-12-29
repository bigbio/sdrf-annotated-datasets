# PXD069785 (library): partial annotation, dataset BLOCKED

Status: BLOCKED (see BLOCKED.md). This file is a draft and has had no independent review.

- Rows: 24; columns: 39; organism: Mus musculus; instrument: Q Exactive HF.
- Templates: ms-proteomics v2.0.0, vertebrates v1.1.0.
- Validation: parse_sdrf passes with warnings (technical replicate absent; some ontology parent checks unverified offline). Evidence manifest and coverage pass.
- sdrf-tools rules: label blocker (TMT belongs to the phosphopeptide runs, not to these).
- Evidence: PMID 41740736, doi:10.1016/j.mcpro.2026.101537, https://www.ebi.ac.uk/pride/archive/projects/PXD069785

## Samples and files
One pool of all conditions, 24 high-pH fractions (002388-002409, 002413, 002414), DDA library.

## Open items
- Spectronaut used dynamic run-specific mass tolerances; precursor and fragment tolerances are not available.
- Cleavage rule and variable modifications of the Spectronaut search are not listed; modifications rest on BGS Factory Settings defaults and the IAA step.
- Acquisition parameters (collision energy, windows, scan range) were read from one run of this analysis and applied to all its runs.
- The 15 TMTpro phosphopeptide runs (QexHF03_002967-002981) are not annotated in any SDRF: no source gives the channel to sample map, so the dataset as a whole is BLOCKED.
- No code or data repository is linked from the paper; sdrf-tools curated failed (truncated GitHub listing) and channel-evidence did not finish.
- Pool composition by individual animal is not stated; disease and strain are not available.
- sdrf-tools rules and reconcile raise a label blocker because the project record mentions TMTpro, which applies to the phosphopeptide runs; the Fig. 1 caption words the TMT step ambiguously (before global and phospho arms), while the graphical abstract states label-free peptides for DIA.

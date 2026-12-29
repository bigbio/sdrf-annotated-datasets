# PXD068530: BLOCKED

## Reason
The sample structure behind the six runs cannot be established. No SDRF was built, and there is no evidence manifest or provenance record.

- The file names give two arms, three runs each (Con1-3, Cal1-3). The PRIDE sample protocol says sorted mouse bone marrow ILCPs were cultured with or without 100 nM calcitriol for 3.5 days, so the Con/Cal condition mapping is supported.
- Nothing read states whether Con1-3 (and Cal1-3) are independent cultures or cell preparations, or repeat injections of one preparation. Run suffixes do not establish biological replicates.
- All three Con file names carry the field B-B6 and all three Cal names carry B-B7. If this is the autosampler position (not confirmed from the raw acquisition metadata), each arm was injected from one vial position, which would point to reinjections rather than three samples.
- The Spectronaut experiment file (.sne) records no replicate numbers, and the run condition label is "Not Defined".
- The paper (PMID 42520118, doi:10.1073/pnas.2600260123) is not open access and is not in PMC. The publisher returned HTTP 403 for both the full text and the SI appendix. Europe PMC lists no supplement, a figshare search by DOI returned nothing, and a web search found no preprint.

Six source names would assert independent samples; two source names with technical replicates 1-3 would assert reinjection. Neither is established.

## What would unblock
The proteomics Methods, figure legend or SI appendix of the paper, or a statement from the submitter, saying what each of the six runs is (independent biological replicate, with the mice or pooling behind it, or reinjection).

## Partial files
- runs_draft.tsv: run, file, condition, acquisition time.
- technical_draft.tsv: run-level settings from the .sne (not built or validated).

## To check when annotating
- Instrument: the per-run raw metadata in the .sne says timsTOF Ultra 2 (serial 1911342.00069). The PRIDE record says timsTOF Pro 2. Use Ultra 2 and record the conflict.
- Search (Spectronaut 19.9 directDIA): database uniprot-taxonomy_10090_unique.fasta, Trypsin/P, fixed Carbamidomethyl (C), variable Acetyl (protein N-term) and Oxidation (M). The settings show peptide length 7-52 and missed cleavages 2. Tolerances are dynamic.
- LC: PRIDE states EASY-nLC 1200. The raw metadata gives a 14.4 min gradient length.

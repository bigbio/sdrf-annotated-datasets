# PXD077018 SDRF annotation report

## Study
Comparative proteomics reveals a conserved core of tegumental proteins in parasitic flatworms (Int J Parasitol 2026, DOI 10.1016/j.ijpara.2026.104963, PMID 42685998; subscription only, no PMCID, so only the PX/PRIDE record text and the Europe PMC abstract were read). The PX record cites this DOI and the title matches. Submitter: Institut Pasteur de Montevideo (Uruguay).

## Scope, evidence and decisions
sandbox: 38 rows (38 deposited .raw, label free, 1 row per file, 31 columns). Templates ms-proteomics + invertebrates (v1.1.0), declared on all rows.

Deposited vs annotated: PROXI file list (re-derived, saved as scratch raw_files.txt) holds 38 .raw plus PatternLab .sepr2 search outputs (not annotated, not raw). All 38 raw files annotated. The PRIDE FTP directory page timed out, so the list rests on PROXI only.
- Hm (Hymenolepis microstoma, NCBITaxon:85433): WWE and TEF, biological replicates 1-4 x technical replicates 1-2 = 16 raw.
- Mc (Mesocestoides corti, NCBITaxon:53468): same design = 16 raw (the Mc_TEF replicate 2 files are named RepBiol2; read as biological replicate 2).
- Em (Echinococcus multilocularis, NCBITaxon:6211): WWE and TEF, 3 replicates, one raw each = 6 raw (named rep1-3; technical replicate 1).
Source name = species_fraction_replicate; assay name = raw file base name. Species accessions verified live in OLS (NCBITaxon exact matches). PRIDE lists the organism as "unidentified cestode" (NEWT:48092), which is not used because the file names and protocol name the three species.

Sample mapping: WWE = whole-worm extract (stated in the abstract and protocol); TEF = tegument-enriched fraction (INFERRED expansion; the abbreviation is not expanded in the record text I could read). organism part: whole body (BTO:0001489) for WWE, integument (BTO:0000634) for TEF, taken from the PRIDE sample attributes, both verified in OLS. "integument" is the submitter's BTO choice for tegument. factor value[organism part] repeats this (WWE vs TEF).

Technical: DDA; Mc and Hm on Q Exactive Plus (MS:1002634), Em on Orbitrap Exploris 240 (MS:1003094), per the sample processing protocol. Trypsin; DTT/IAA in-gel (stated); HCD stepped NCE 25;30;35; MS1 200-2000 m/z; precursor tolerance 35 ppm (Comet, PatternLab V); carbamidomethyl C fixed and oxidation M variable (stated in the data processing protocol; the deposited .sepr2 files were not opened). Fraction 1 on every row (in-gel digestion of a 1 cm gel lane, no fractionation).

Validation: parse_sdrf per template with --use_ols_cache_only (structural only; OLS dependencies are not installed here, so ontology terms were checked by hand in OLS) = pass for ms-proteomics and invertebrates; sdrf_review.py = [OK].

## Values left not available / not applicable
- developmental stage: not available. The abstract says "larval and adult stages" across species but not which species or sample is which (Mc and Em tegument work is probably larval, Hm adult; not stated in accessible text).
- strain or breed, cell type: not available (not stated).
- disease: normal (healthy-parasite comparison; no disease studied).
- fragment mass tolerance: not available (only the precursor tolerance is stated).

## Conflicts
- Instrument: PRIDE/PX structured field says Q Exactive HF; the protocol says Q Exactive Plus (Mc, Hm) and Exploris 240 (Em). The protocol was followed; raw headers could not be read from this environment, so the conflict is unresolved.
- Em technical replicates: one raw per replicate, so the 3 Em replicates are treated as biological replicates (the "rep" names) with technical replicate 1.
- Protocol says "minimum of three biological replicates"; Hm and Mc have 4 deposited, which was followed.

## Stated vs INFERRED
Stated: species, WWE/TEF design, instruments per species, enzyme, reduction/alkylation, fragmentation, tolerances, search modifications, replicate numbers from file names. INFERRED: TEF expansion, biological replicate numbering equal to the file-name index, Em replicates as biological.

## Review status
pending

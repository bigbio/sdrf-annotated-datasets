# PXD000965 SDRF annotation report

## Study
N-glycosylation site occupancy in human prostaglandin H synthases (hPGHS-1, chimera, hPGHS-2) expressed in Pichia pastoris. Kukk, Kasvandik, Samel, Springerplus 2014;3:436, doi 10.1186/2193-1801-3-436, PMID 25170432, PMC4147080 (Results cite PXD000965; Europe PMC text-mines it).

## Scope, evidence and decisions
sandbox: 7 rows (7 deposited RAW x 1 label-free channel), template ms-proteomics v1.1.0 only. Deposited-vs-annotated: PRIDE v3 files/all lists 7 RAW + 5 MaxQuant txt_*.zip search outputs (not annotated, not raw); all 7 RAW annotated. Same 7 RAW in the PX record.

Run->sample map (INFERRED from file names + paper Table 2): COX1_aspn_try_gluc = hPGHS-1 (paper: AspN+trypsin+GluC), COX2_try = hPGHS-2 (trypsin only). The paper never uses "COX1/COX2" (reading as hPGHS-1/-2 is an inference). QC_B3_AspN_try (130207_20, Feb 2013, no "COX" token) is source "QC_B3": AspN+trypsin matches the chimera digest in the paper, but the paper mentions no QC sample, so identity is left unresolved and the factor value just repeats the source label.
Instrument (INFERRED): Orbi1 = LTQ Orbitrap XL, Orbi2 = Q Exactive. Basis: PRIDE/PX list both instruments, the paper used both, the deposited search zips are named ltq_ot_xl / q_ex, file prefixes Orbi1/Orbi2. RAW headers were not read (no binary access in this environment); the paper does not say which samples ran on which instrument.
Organism: the analyte is recombinant human protein (Homo sapiens) from a P. pastoris host; both are registered by PRIDE and both are in the MaxQuant database, so two characteristics[organism] columns are used (NCBITaxon labels as written; Komagataella pastoris = NCBITaxon:4922 verified in OLS).
Modifications (paper Methods, MaxQuant 1.4.0.8; the deposited txt zips were not opened, so not read from search outputs): carbamidomethyl C fixed; oxidation M variable; deamidation N,Q variable (UNIMOD:7); deamidated N with 18O (UNIMOD:366, verified in OLS) variable. A fixed C-terminal 18O(2) (UNIMOD:193) was added only for "some samples" with residual-trypsin exchange; which runs is not stated, so it is omitted from the rows. DTT/iodoacetamide stated.
Technical replicate counter (1-3 per source) is a uniqueness index ordered by instrument/file name, not a stated replicate design: runs of one protein may be different gel bands/glycoforms (chimera two bands, hPGHS-2 two glycoforms) or instruments. Biological replicate = 1 for all.

## Values left not available / not applicable
- dissociation method, precursor/fragment tolerance: not available (paper: HCD/CID and tolerances not stated; "all other parameters default").
- organism part, disease, cell type: not applicable (purified recombinant protein from gel band).
- extra cleavage agent columns: not applicable where fewer than three enzymes were used.
- Fractionation: none stated (fraction 1). Gradient 8-50% B over 1 h on both instruments (not captured in a column).

## Conflicts
PRIDE modifications field lists acetyl/hydroxylation/18O/IAA/deamidation (CV MOD terms); only those stated in the paper's search were used. Instrument order in PRIDE history differs between revisions, no content conflict.

## Review status
pending (not yet reviewed). Validated with parse_sdrf (structural only, OLS cache unavailable) and sdrf_review.py [OK].

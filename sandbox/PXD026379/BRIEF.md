# PXD026379 SDRF annotation report

## Study
Alteration of DAMPs and regulated cell death under hyperlipidemic stress (Uyy E et al., "Regulated cell death joins in atherosclerotic plaque silent progression", Sci Rep 2022;12:2814, PMID 35181730, PMC8857202, DOI 10.1038/s41598-022-06762-y; the paper's abstract cites PXD026379, so the PX link is correct). Label-free DDA of ascending thoracic aorta from New Zealand White rabbits.

## Scope, evidence and decisions
sandbox: 58 rows x 33 cols (ms-proteomics + vertebrates v1.1.0), validated with parse_sdrf per template (structural only, OLS cache unavailable; every accession checked live in OLS) and sdrf_review.py [OK].

Deposited vs annotated: PX record (proteomecentral PROXI, resultType=full) lists 58 raw files (+ .msf / .msfView / .pdResult / .pdResultView, checksum.txt). All 58 annotated, 0 excluded. PRIDE FTP listing timed out twice in the cloud browser, so the list rests on the PX record only. The .msf was not opened (multi-GB, FTP unreachable), so search settings come from the Methods.

Groups (paper Methods/Fig 1): 29 healthy male 12-week-old NZW rabbits; C n=7 (chow 12 wk), Ae n=6 (high-fat 8 wk then chow 4 wk), As n=8 (high-fat 8 wk then chow + atorvastatin 3 mg/kg + evolocumab 25 mg/kg weekly, 4 wk), Al n=8 (high-fat 12 wk). File-name codes C / Ae / As have exactly these animal counts (7/6/8 animals, 2 runs each). Code `Au` has 8 animals and no `Al` code exists in the deposit, so Au = Al (late atherosclerotic, 12 wk high-fat) is INFERRED from the count and the absence of any other group.
Tissue: ascending thoracic aorta, 30 mg homogenised in 8 M urea / 1% DOC / 100 mM Tris-HCl. LC-MS: Easy-nLC II + LTQ Orbitrap Velos Pro, 90 min gradient, Top15 DDA, 60k, m/z 350-1700, CID. Search: Proteome Discoverer 2.4, UniProt 9986, Met oxidation dynamic, Cys carbamidomethyl static, 2 missed cleavages, label-free.

Row design: source name = rabbit_<group>_<animal number from file name>; each animal has two runs (_1/_2), annotated as technical replicates 1/2 (INFERRED from naming; the paper does not describe duplicate injections). biological replicate = animal index within group. Timestamp suffixes in some file names (e.g. _200727234107) are kept in comment[data file] and assay name as deposited. Disease: C = normal, Ae/As/Au = atherosclerosis (MONDO:0005311 verified). Factor value[treatment] = the group diet/treatment text.

## Values left not available / not applicable
- developmental stage: not available (only "twelve weeks old" stated; adult not stated).
- precursor/fragment mass tolerance: not available (not in Methods; .msf unread).
- reduction/alkylation reagent: not available (search fixes Carbamidomethyl, reagent not stated in this paper).
- cell type: not applicable (bulk tissue).

## Stated vs INFERRED, conflicts
- INFERRED: cleavage agent Trypsin. Digestion is only "processed as mentioned previously" (ref 38), so the enzyme is unstated here; the template forbids not available for this column. Treated as trypsin by convention; reviewer should confirm from ref 38 or the .msf.
- INFERRED: Au = Al group; technical replicate for the _1/_2 pairs.
- CONFLICT: instrument. PX record says LTQ Orbitrap Velos (MS:1001742); paper Methods say LTQ Orbitrap Velos Pro. Paper used (OLS term "Orbitrap Velos Pro", MS:1003096). Raw headers not checked.
- PX modifications field says "No PTMs"; Methods state Carbamidomethyl (fixed) and Oxidation (variable), used.
- MS1 scan range 350-1700 m/z from Methods.

## Review status
pending

# PXD030797 SDRF annotation report

## Study
Comparison of SPEED, S-Trap, and In-Solution based sample preparation methods for tandem mass spectrometry (sheep kidney cortex and plasma; Univ. of Otago / Christchurch Heart Institute). PX record: "publication pending", no paper linked, so no paper could be checked (searched none; Europe PMC fetch was rate limited).

## Scope, evidence and decisions
sandbox, 18 rows x 31 columns, templates ms-proteomics + vertebrates (v1.1.0).

Deposited: 18 `.wiff.scan` acquisition files (9 plasma `PS`, 9 kidney `T`), 18 X!Tandem `.t.xml` outputs, a sheep TrEMBL+iRT fasta and `Proteome_xchange_meta_data_file_DDA.txt`. The `.wiff` companions are NOT deposited, only `.wiff.scan`; `comment[data file]` therefore uses the deposited `.wiff.scan` names (no peak lists). Annotated: all 18 files, 1 row each (label free). Reconciled: 18 deposited = 18 annotated.

Run -> sample map taken from the submitter's own `Proteome_xchange_meta_data_file_DDA.txt` (STATED): sample 1..18, odd = plasma, even = kidney cortex; heart failure = samples 1,2,7,8,13,14, normal = the rest; all adult female Ovis aries; TripleTOF 5600+, trypsin, TCEP. File names in that sheet use `DDA2_T*` for kidney but the deposit has `DDA_T*`; deposited names used (T14 `.t.xml` is misnamed `T14_`). Accessions verified live in OLS: heart failure MONDO:0005252, cortex of kidney UBERON:0001225, TripleTOF 5600+ MS:1002584; blood plasma UBERON:0001969 taken from the spec TERMS; TCEP PRIDE:0000609 from spec; Ovis aries NCBITaxon:9940 from PX record.

## Left not available / not applicable
- Sample-prep method (SPEED / S-Trap / in-solution), the study's actual design variable: no file-to-method key anywhere (not in the metadata sheet, not in file names). Not annotated; factor value is disease only. This is the main reason for sandbox.
- alkylation reagent: the sheet says `NT=CIAA; AC=PRIDE:0000598`, but PRIDE:0000598 is the column-level term "alkylation reagent", not a reagent, and "CIAA" is ambiguous; set to not available.
- modification parameters, mass tolerances: search was X!Tandem (`.t.xml` 19-78 MB, not read); PX says no PTMs. Not available rather than assumed Carbamidomethyl.
- age, strain/breed, treatment, material type: not stated. cell type: not applicable (tissue/plasma).
- biological replicate = 1 for all (each sample distinct source; sheet states 1).

## Stated vs inferred
Stated: all sample attributes above (submitter sheet). Inferred: none intended. Biological replicate/disease belong to the submitter sheet, not a paper.

## Conflicts
Instrument: PX says TripleTOF 5600, sheet says 5600+; sheet used (not checked in `.wiff`).

## Review status
Review status: pending.

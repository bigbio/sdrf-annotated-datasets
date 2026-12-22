# PXD030966 SDRF annotation report

## Study
Human Wharton's jelly mesenchymal stem cells secretome inhibits human SARS-CoV-2 and avian IBV coronaviruses.
Hussein et al., Cells 2022 11(9):1408, DOI 10.3390/cells11091408, PMID 35563714 (Data Availability cites PXD030966: verified on the MDPI full text). CCHE-57357, Cairo.

## Scope, evidence and decisions
sandbox: 3 rows x 36 cols, templates ms-proteomics + human (primary cells, so no cell-lines template).

- Deposited vs annotated: PROXI, PRIDE v3 files/all (worked on one attempt) and the PRIDE FTP listing agree on 12 files: 3 runs 211110-SP0047_M-1/2/3 (.wiff + .wiff.scan, .mgf, .mzid.gz). All 3 .wiff annotated; .wiff.scan/.mgf/.mzid are companions/results.
- Sample: serum-free conditioned medium (48 h, at 80% confluency) of hWJ-MSCs from umbilical cords (DMEM/F12 + 10% FBS culture), acetone-precipitated. Single sample; the paper says the profiling "was run in triplicate" and merged.
- M-1..M-3 = technical replicates 1-3 of one biological sample: INFERRED (paper does not say whether the triplicate is injection-level or separate secretome batches; the identical sample code SP0047 supports injection replicates).
- Prep (stated): 8 M urea/Tris, TCEP 5 mM (PRIDE:0000609), IAA 10 mM, trypsin 30:1 overnight, StageTip. In-solution; no fractionation described -> fraction 1, fractionation method not applicable (no SDS-PAGE/PRIDE:0000568 fractionation is described for the MS samples).
- MS (stated): TripleTOF 5600+ (paper = PX), Eksigent nanoLC 425, 120 min gradient, DDA top-40, MS1 400-1250 m/z.
- Search (stated, PeptideShaker 1.16.26 / X!Tandem): 20 ppm precursor, 10 ppm fragment; Carbamidomethyl C fixed; Oxidation M, Acetyl protein N-term, Acetyl K, pyro-carbamidomethyl (Ammonia-loss on N-term C, UNIMOD:385) variable. PX "No PTMs" is overridden. The deposited mzid were not read (would be authoritative for mods).
- Dissociation CID (MS:1000133): INFERRED from instrument class (TripleTOF beam-type CID), not stated.

## Values left not available / not applicable
- age, sex, developmental stage, individual: not available (cord donors from 20 mothers; neonatal sex/pooling of donors for this secretome not stated).
- fractionation method: not applicable (in-solution, unfractionated).
- material type omitted (secretome fits none of the template values).
- No factor value: single condition.

## Conflicts
PX modifications "No PTMs" vs paper search mods: paper used.

## Review status
pending

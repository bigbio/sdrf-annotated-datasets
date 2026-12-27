# PXD000678: BLOCKED (sample identity of runs not establishable)

No SDRF, evidence manifest or provenance record was produced.

## Study

- ProteomeXchange: https://www.ebi.ac.uk/pride/archive/projects/PXD000678
- Publication: Ly et al., eLife 2014;3:e01630, PMID 24596151, DOI 10.7554/eLife.01630 (PMC3936288)
- Organism: Homo sapiens; NB4 acute promyelocytic leukemia cell line; counterflow centrifugal elutriation (asynchronous population plus six elutriated fractions); label-free DDA
- 260 raw files in the PRIDE listing, plus two MaxQuant archives (mq-FullPhospho2.zip, mq-FullMethylAcetyl.zip)
- No file in datasets/ or sandbox/ cites this accession, PMID or DOI

## Why it is blocked

1. 28 runs (EXP14_*, EXP15_*) are not described anywhere. The PRIDE protocols name only the single-shot submissions 483, 581, 561 and the hSAX submission 2441 (written twice). The paper describes three single-shot biological replicates in technical triplicate (63 runs) and one hSAX "deep proteome" experiment. Nothing says what EXP14 and EXP15 are: separate elutriations, repeat preparations of one, or how they were lysed and digested.
   - The deposited experimental design gives only their elutriation fraction (F0 to F6); the search used Trypsin/P.
   - The acquisition path stored in most EXP15_F* headers reads EXP14_F*, although the vial positions differ from the EXP14 runs (for example RC2 against RB2 for F1). This does not settle whether they are different biological samples.
2. No source maps the single-shot prefixes to biological replicates. Figure 3 figure supplement 1 labels samples "Biorep1..3 Techrep1..3" without file names. Reading 483, 561 and 581 as biological replicates and L1 to L3 as injections is consistent with the paper and the run order, but it is an inference from run names.
3. The paper does not say whether the hSAX experiment used one of the three single-shot elutriations or another one.

Without this, source names (one per biological sample) and biological replicate numbers cannot be assigned across all 260 runs.

## Established facts (reusable)

Run-to-fraction map: `experimentalDesignTemplate.txt` in both MaxQuant archives covers all 260 runs (F0 = asynchronous, F1 to F6 = elutriation fractions; the Fraction column gives the hSAX fraction).

Per-run instrument and method, read from the headers of all 260 raw files:

| Runs | n | Instrument | Acquisition | Method length | Protease (MaxQuant summary.txt) |
|---|---|---|---|---|---|
| 483/561/581 L1-L3 AIL00-06 | 63 | LTQ Orbitrap Velos | CID, ion-trap MS2, Top15 | 156 min method | Trypsin/P |
| EXP14_*, EXP15_* | 28 | Q Exactive | HCD 25 NCE, Top10 | 240 min | Trypsin/P |
| PT2441S1-S7, hSAX fractions 1-6 | 42 | Q Exactive | HCD 25 NCE, Top10 | 240 min | Lys-C/P |
| PT2441S1-S7, hSAX fractions 7-12 (includes PT2441S5FPE12_2ndinj) | 43 | Q Exactive | HCD 25 NCE, Top10 | 140 min | Lys-C/P |
| PT2563S1-S7 | 84 | LTQ Orbitrap Velos Pro | CID, ion-trap MS2, Top15 | 156 min method | Trypsin/P in the search; paper: Lys-C then trypsin |

- Search (MaxQuant 1.3.0.5, parameters.txt and mqpar.xml): carbamidomethyl (C) fixed; 20 ppm FTMS and 0.5 Da ITMS fragment tolerance. The paper gives a 7 ppm initial precursor tolerance. The phospho archive adds Phospho (STY) and the other archive adds methyl, dimethyl (KR) and acetyl (K), on top of oxidation, protein N-terminal acetyl, deamidation and pyro-Glu.
- PT2563S1FP1E7 is assigned to F4, hSAX fraction 7, in the design file (there is no PT2563S4FP1E7), so its "S1" is a naming slip.
- Disagreements with the record: PRIDE and the paper do not mention the Velos Pro; the paper describes Orbitrap MS2 at 17,500 resolution for the Velos runs, but their headers show ion-trap CID; the paper gives a 220 min gradient for Lys-C digests, but the PT2441 methods are 240 and 140 min.

## Sources tried

- Read: PRIDE record and file list, Europe PMC full text, eLife article record (including the author response), supplementary files 2, 3 and 5 (first rows and a text search) and 1 and 4 (header row), Figure 3 figure supplement 1, design, parameter and summary files of both MaxQuant archives, raw headers.
- Not read: the Dryad peptide-evidence deposit (doi:10.5061/dryad.2r79q; the API answered 403), Europe PMC supplementaryFiles (HTTP 500; the files were taken from the eLife CDN instead).

## What would unblock it

A statement from the authors or a sample sheet giving (a) what EXP14 and EXP15 are and how they were prepared, (b) which of 483, 561 and 581 is which biological replicate, or confirmation that each is one, and (c) whether the hSAX elutriation is one of those replicates.

The hSAX subset alone (PT2441 and PT2563, 169 runs) has a documented sample structure (one elutriation, seven populations, two digests) and could be annotated as its own SDRF if a partial annotation is wanted.

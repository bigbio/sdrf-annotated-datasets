# PXD015099: BLOCKED (partial files provided)

## Reason
1. The study compares five developmental stages/sexes (egg, L3, L4, adult female, adult male; 4 replicates each), but no source read maps any raw file to a stage. The factor of the study cannot be annotated.
2. There are 32 DIA runs (170613_Tao_TiO_{1-8}_{1-4}) for 20 quantified samples. The deposited Spectronaut experiment contains only groups 1, 5, 6, 7 and 8. The content of groups 2, 3 and 4 is unknown.
3. Whether the 4 runs of a group are biological replicates or injections is not stated in any source read. The composition of the DDA library samples is not stated either.

## Evidence checked
- PRIDE record and file list; article abstract (full text is not open access).
- Supplements mmc1.pdf (Figure S1) and mmc2.xlsx (Tables S1-S8). S6 and S7 give values per stage and replicate, with no run names.
- Raw headers and methods of all 48 runs: vial positions GA1-GD8 in run order; no sample names or stage labels.
- pdResult: library search of the QE TiO fractions (plus one FeNTA run that is not deposited); no DIA runs.
- Spectronaut .sne: run paths and parsed-from-filename fields only for the 20 runs; no stage labels found by text scan (not a full parse of the binary).
- Perseus session (.sps): columns already renamed L3_1..Egg_4; no run names found.
- Griffith repository record for the article: no readable manuscript file found.

The column order in the Perseus session (L3, L4, Af, Am, Egg) might follow run order (groups 1, 5, 6, 7, 8). This is a guess and was not used.

## What would unblock
- A run-to-sample table from the submitter (Spectronaut condition setup or sample sheet), including what groups 2-4 are.
- The article Methods (replicate design, library composition).
- Alternatively, a quantitative re-analysis of the raw DIA files matched against Table S7; not attempted.

## Also to confirm
PRIDE lists iTRAQ as quantification method; the protocol describes no labelling. sdrf-tools rules and reconcile report this as a blocker.

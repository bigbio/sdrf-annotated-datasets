# PXD052609: blocked, TMT channel map not available

Study: "Pharmacoproteomic profiling identifies secreted markers for aberrant drug action"
(PRIDE https://www.ebi.ac.uk/pride/archive/projects/PXD052609; preprint doi:10.1101/2024.10.16.618637).
No SDRF was built: no source that could be read says which sample is in which TMT channel.

## What is established

263 RAR-packed raw files, each mapped to one Mascot `.dat` file by the sheet
`mapping pname dat and raw ` of the deposited `20240521_SK_exp2TMT_DILI.xlsx`.
Its `PRIDE` sheet gives experiment type, time point, compound and concentration per sample
identifier (P number). The raw header of the first file of each P number gives the instrument.

| P number | Files | Plex | Instrument | Sheet entry |
| --- | --- | --- | --- | --- |
| P0320071B | 24 | TMTpro | Q Exactive Plus | **none** |
| P0320087B | 8 | TMTpro | Orbitrap Exploris 480 | secretome, CID1067700 + benzbromarone, 25 uM each, 2h |
| P0320345B, P0320361B | 24 + 24 | TMTpro | Q Exactive Plus | cell-based TPP, imipramine 20 uM, 90 min |
| P0320581B, P0320597B | 23 + 24 | TMTpro | Q Exactive Plus | cell-based TPP, rotenone 20 uM, 90 min |
| P0321397B | 8 | TMT (11-plex by file name) | Orbitrap Eclipse | secretome, thapsigargin 500 nM, 2h & 8h |
| P0327023B, P0327039B | 24 + 24 | TMTpro | Q Exactive Plus | cell-based TPP, antimycin A 20 uM, 90 min |
| P0327465B, P0327481B | 24 + 24 | TMTpro | Q Exactive Plus | cell-based TPP, troglitazone 20 uM, 10 min |
| P0329824B | 8 | TMT (11-plex by file name) | Orbitrap Exploris 480 | secretome, brefeldin A 1 uM, 2h & 8h |
| P0329835B | 8 | TMT (11-plex by file name) | Orbitrap Exploris 480 | secretome, brefeldin A 5 uM, 2h & 8h |
| P0330348B | 8 | TMT (11-plex by file name) | Orbitrap Exploris 480 | secretome, tunicamycin 500 nM, 2h & 8h |
| P0336541B | 8 | TMT (11-plex by file name) | Orbitrap Eclipse | secretome, D609 50 uM, 2h & 8h |

Search settings (header of one `.dat` per P number): Trypsin/P, 10 ppm, 0.02 Da;
fixed Carbamidomethyl (C) and TMT on K; variable Acetyl (protein N-term), Oxidation (M) and
TMT on peptide N-term. The protocol text says digestion used trypsin and Lys-C.
The protocol text names Q Exactive and Fusion Lumos; the raw headers read here show the
instruments in the table, so take the instrument from the raw files.

## What is missing

1. Channel to sample: for each P number, the condition (vehicle or compound, concentration,
   time point or temperature, replicate) in every TMT channel, including unused channels.
2. The compound and design of P0320071B (24 of the 263 files).

## What was tried

- PRIDE record and protocols: no channel assignment.
- The deposited workbook, both sheets: no channel column.
- `.dat` headers: `QUANTITATION=` is empty in the header inspected; one complete `.dat` had no
  sample or channel labels in a keyword search.
- Raw headers: instrument read from one file per P number; text fields listed for four of them showed acquisition path, vial position,
  method and instrument, with no sample description.
- File lists of the sibling deposits PXD052568 and PXD052601: the only non-raw, non-`.dat` file
  is a workbook of the same name. PXD065018 has a raw-to-`.dat` table for other runs.
- Publication: only the preprint was found. Europe PMC serves no full text or supplement for it,
  and bioRxiv is not reachable under the network policy of the annotation session, so its methods
  and supplementary tables were **not read**.

Not used: standard TPP temperature layouts, reporter intensities or file order. None of these
is a stated assignment.

## What would unblock it

- The preprint's methods and supplementary files (download them by hand from bioRxiv), if they
  give the channel layout of the secretome and TPP experiments; or
- a sample sheet from the submitters (Cellzome) giving P number, TMT channel, compound,
  concentration, time point or temperature and replicate, plus the entry for P0320071B.

P0320581B has no B17 file in the deposit (23 files instead of 24).

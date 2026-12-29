# PXD016333 SDRF annotation report

## Study
Comparative proteomic analysis of Leishmania parasite isolates obtained from visceral and cutaneous leishmaniases patients (Dinc M, Yalcin T, Cavus I, Ozbilgin A. Parasitology 2022;149:298-305; DOI 10.1017/S0031182021001967; PMID 34758895; PMC11010476; the PX record links this paper and the PMC text matches the study). Verified: paper describes the 15 gel samples and the 9 shotgun samples deposited here.

## Scope, evidence and decisions
sandbox, 290 rows x 28 cols (290 deposited .raw, one row each; label-free). Template: ms-proteomics v1.1.0 only (no organism template fits a protist; no cell-lines, no human).

Deposited vs annotated: PRIDE FTP README (file list derived myself from the PX record `datasetFiles` and README.txt, 290 .raw) = 290 annotated. Not annotated: gel images, 9 .mzid.gz, 9 .dat, 9 merged .mgf, .rar bundles, FASTAs (not vendor raw / no sample rows). The 2D-PAGE gel arm (15 samples, MALDI-TOF/TOF on Bruker Autoflex) has no deposited raw files, so it is not annotated.

Design (stated, Methods): 9 isolates (shotgun), digested in solution (DTT, IAA, trypsin 1:100), high-pH RP offline fractionation, 96 -> 16 concatenated fractions, each fraction run twice on LTQ XL (DDA, top 9, CID 35%, m/z 400-1800). Search: Mascot 2.3 + SearchGUI (carbamidomethyl fixed, oxidation variable, 1.0 Da precursor / 0.5 Da fragment in SearchGUI; Mascot 1.2/0.6 Da). I used the SearchGUI values (the paper's first-stated tolerances).
- source name = isolate code (121, 240, 259, 285, 495, 615, CRT01, crt02) taken from file names / mzid names / merged mgf names.
- comment[technical replicate] 1/2 = the two LC-MS runs of each fraction (file token _1_/_2_, Run1/Run2). Extra files with the same fraction and run (`*devam`, `*tekrar`-duplicates, second 495_F12_2) get technical replicate 3 so the key is unique (INFERRED: these are continuation/repeat injections; 495 has two files named F12_2 and no F13).
- Fractions 1-16 from the file names (stated by Methods: 16 fractions).
- disease / factor: isolates 240, 495, 628 are visceral leishmaniasis (file prefix VL_, gel names VL-240/495/628; paper: VLi = L. infantum); isolates 121, 259, 285, 615, CRT01, crt02 are cutaneous leishmaniasis (file prefix CL_ / gel names CL_121, CL-259, CL-285, CL-615, CL-crt01, CL-crt02). The VL/CL assignment is INFERRED from submitter file and gel naming, not from a table in the paper.
- organism: VL isolates = Leishmania infantum (NCBITaxon 5671, stated as VLi). CL isolates: the paper has CLi (L. infantum) and CLt (L. tropica) groups but no isolate-to-species table is in the text or the PX record, so these rows use the genus Leishmania (NCBITaxon 5658) rather than guess.
- MONDO:0005445 visceral leishmaniasis, MONDO:0005446 cutaneous leishmaniasis, NCBITaxon 5658/5671 verified live in OLS today.

## Values left not available / not applicable
- organism part, cell type: not applicable (in vitro promastigote culture; the parasite has no tissue; templates allow N/A). Culture medium (NNN, RPMI-1640 + 10% FCS) has no column in ms-proteomics, so not recorded.
- Mass-spec collision energy: 35% stated but column omitted (value would be "35% NCE" for HCD style; CID normalized energy kept out to avoid a pattern mismatch).

## Stated vs INFERRED
STATED: instrument (LTQ XL, Methods and PX record agree), trypsin, DTT/IAA, fractionation, tolerances, mods, DDA, scan range, two runs per fraction, three-group design.
INFERRED: VL/CL per isolate code; replicate numbering; technical replicate 3 for repeat files; run=technical replicate.

## Conflicts
- PX/PRIDE "modifications: No PTMs" contradicts Methods (carbamidomethyl + oxidation); Methods used.
- Paper says 32 raw files per sample; deposit has 33 for isolates 628 and 615 (extra repeat injections) and 495 has an unnumbered duplicate F12.
- Not checked: raw file headers (not readable here); .dat/.mzid search outputs not opened.

## Open points for the reviewer
CL isolate species (CLi vs CLt) unresolved; unlocking needs the paper's supplementary material_1 or the mzid/Mascot outputs. Pages not read: Supplementary material_1 of the paper.

## Review status
pending

# PXD022203 - blocked: TMT channel-to-sample map not available

Study: Chu et al., Front Pharmacol 2021, doi:10.3389/fphar.2021.619732. MHCC97-H hepatocellular carcinoma cells
with or without Celastrus orbiculatus extract (80 ug/ml, 24 h); 14 Thermo RAW fractions (S9323TQ_1 to _14).

## What is established
- Deposited MaxQuant 1.5.2.8 settings: TMT6plex (six channels, N-term and Lys), fractions 1-14, Trypsin/P,
  variable Acetyl (protein N-term), Oxidation (M), Deamidation (NQ), fixed Carbamidomethyl (C).
- Raw header of S9323TQ_1: Q Exactive (Orbitrap), EASY-nLC, method name Proteome_TMT_onecolumn_40min_TOP20_30s_12Fr.

## What is missing
Which TMT channel holds which sample (treated or control), how many replicates there are, and whether all six
channels were used.

## Sources checked
- PRIDE record and file list: no design or sample sheet. The protocol text mentions "TMT/iTRAQ" and Protein Pilot.
- Paper (PMC8044863 full text, Figure 3) and corrigendum (PMC8766711): no channel or replicate assignment;
  the paper links no supplementary tables or code repository in its text.
- Deposited mqpar.xml (experiments left blank) and combined/txt summary.txt and parameters.txt in combined.zip:
  no channel names.
- First 256 KB of S9323TQ_1.raw: no channel annotation.
- Not read: the publisher page (host blocked by the network policy). `sdrf-tools channel-evidence` failed on a
  Europe PMC server error.

## Other conflicts to resolve
- The paper and PRIDE text describe 18 fractions and iTRAQ ratios with Protein Pilot; the deposit holds 14 RAW
  files and a MaxQuant TMT6plex search.
- PRIDE lists the organism as "Celastrus" (the source of the extract); the samples are human cells.

## What would unblock it
The authors' channel assignment (TMT 126-131 to treated/control replicates).

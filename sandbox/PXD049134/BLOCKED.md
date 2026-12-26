# PXD049134: blocked, no public map from raw file to study group

## What is known

- Publication: Gantier et al., Stem Cell Res Ther 2024, doi:10.1186/s13287-024-03673-9 (PMC10935817).
- Liver-disease study: paracetamol (APAP) induced acute liver failure in male NOD/SCID mice,
  with or without intrasplenic injection of human stem-cell-derived hepatic progenitors.
- Liver proteomics (Fig. 6): three groups, No APAP (n=3), APAP only (n=4) and
  APAP + GStemHep (n=5), livers taken 6 h after cell injection (9 h after APAP).
- Deposit: 12 files `J_D220525_MDIA_P2887_SExp01-BID001_R01.raw` to `...BID012_R01.raw`.
- Raw file headers: Orbitrap Exploris 480, FAIMS DIA method, acquired 2022-05-27 to 2022-05-29,
  sample name `liver` in every file. The PRIDE record lists a 6110 Quadrupole LC/MS, which does
  not match the headers.

## What is missing

Nothing public says which of BID001 to BID012 belongs to which group. The group sizes add up to
12, but assigning BID numbers to groups in order would be a guess.

## What was searched

- PRIDE record and file list (two other files: a STRING interaction XML with no sample names,
  and nothing else naming samples). No search output, condition setup or sample sheet is deposited.
- Article full text and all nine supplementary files (primer and antibody tables, supplementary figures).
- Figure 6: the PCA and heatmap show group colours but no sample or file names.
- The first 40 kB of each raw file (sample name, vial position, instrument method; no group field).
  Vial positions A1 to B4 follow the BID number and carry no group information.

## What would unblock it

One of the following from the authors or Biognosys (project P2887):

- the Spectronaut condition setup or run-level report that pairs each file with its group, or
- a table of BID001 to BID012 with the group (and mouse) for each.

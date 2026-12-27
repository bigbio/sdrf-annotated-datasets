# MSV000089600: not annotated (BLOCKED)

Dataset: "The cytoplasmic LSm1-7 and nuclear LSm2-8 complexes exert opposite effects on Hepatitis B virus
biosynthesis and interferon response" (MassIVE MSV000089600, no ProteomeXchange accession in ProteomeCentral;
paper Front Immunol 2022, PMID 36016928, PMC9396650). HepAD38 cells (HBV replication model), label-free.

## What was established
- 22 vendor .raw files in `raw/`: 18 named `<n>-[G1-S|G1S|G2M...]_TET-Pos|TET-Neg|TET-Neg-INF-Pos<k>_1_A.raw`
  (files 1-9 G1/S tags, 10-18 G2M tags) and 4 named `IgG-1`, `IgG-2`, `LSM3-1`, `LMS3-2`.
- The paper describes six groups (G1/S and G2/M x HBV non-replicating / replicating / replicating + IFN-alpha, n = 3
  independent whole-cell extracts); the 18 run names have the matching shape. Tetracycline removal starts HBV
  replication and IFN-alpha was 500 ng/ml (paper, Results and Figure 1).
- Raw header of `1-TET-Pos1_1_A.raw` (read from the first 4 MB): Orbitrap Fusion Lumos, RSLCnano_FusionLumos, 160 min
  method. MassIVE lists two instruments (Q Exactive HF and Orbitrap Fusion Lumos); which runs used which was not
  determined (the other header reads hit HTTP 429).

## Why no SDRF
1. The meaning of the run-name tokens (TET-Pos = tetracycline present = not replicating, TET-Neg = tetracycline removed,
   INF-Pos = IFN-alpha) is an inference from the paper, not a stated map; the run `1-TET-Pos1` carries no G1/S tag
   and only its number places it in G1/S.
2. The 4 files `IgG-1`, `IgG-2`, `LSM3-1`, `LMS3-2` (apparently an LSm3 immunoprecipitation) are not described in the
   paper text read; their sample, cell line and treatment are unknown.
3. The Methods that carry the digest, instrument settings and search parameters are in the Supplementary Materials
   (Data Sheet) on frontiersin.org, which this session cannot reach (HTTP 403 from the network policy). Enzyme,
   mass tolerances, modifications, fragmentation and the instrument per run could therefore not be verified; MassIVE
   metadata lists "Oxidation [M], Phospphorylation [STY]" as submitter text only, and the MassIVE `params.xml` files
   were not downloaded by rule. The deposit holds no search result files.

## What would unblock it
- The supplementary methods PDF (allow frontiersin.org) or a table from the authors mapping each raw file to
  cell-cycle phase, HBV replication, IFN-alpha treatment and replicate, including what the IgG/LSM3 files are.
- Reading the headers of all 22 raw files (MassIVE rate limit: slow down) for the instrument per run.
- Then an SDRF with 18 rows (plus the IP files if they are described), template `ms-proteomics` + `cell-lines`,
  organism Homo sapiens, HepAD38 with `characteristics[infect]` (HBV) and IFN-alpha treatment as factors.

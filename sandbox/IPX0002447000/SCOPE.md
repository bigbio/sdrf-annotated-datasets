# IPX0002447000 (PXD021293) — scope and decisions

Tranche-2 annotation, 梁锦程 campaign. Final SDRF:
`D:\github\sdrf-annotated-datasets\datasets\IPX0002447000\IPX0002447000.sdrf.tsv`
135 rows x 38 columns, sha256(lf-normalised) `2c744856f3886f9c5fbf05fa52dda178c9eabe0f756a8bf61fce53d2a04300ec`.

## Record

* iProX IPX0002447000 / single subproject IPX0002447001; submission PXD021293, which PRIDE does
  not hold (`/projects/PXD021293` is a 404); PROXI mirrors the iProX deposit and repeats its
  (wrong) instrument term.
* Ye X, Zhou L, Jia J, Wei L, Wen Y, Yan X, Huang J, Gan B, Liu K, Lv Y, Hu G.
  *ITRAQ Proteomic Analysis of Yellow and Black Skin in Jinbian Carp (Cyprinus carpio).*
  Life (Basel) 2020;10(10):226. PMID 33007994, PMC7601221, doi 10.3390/life10100226.
  Full text open access; Methods do **not** name the mass spectrometer.
* Organism *Cyprinus carpio haematopterus* (NCBITaxon:1045269) as deposited. 15 vendor raws
  `Bb02YXC_bjhb1_1..15.raw` (~1.1-1.4 GB, Q Exactive, 100-min single-column DDA), one 45.6 MB
  `Search data.rar` (PD 2.1 exports), `Detected proteins.xlsx`, `NR_annotation.rar`,
  `IPX0002447001.xml`.
* 8064 proteins / 109,904 PSMs across the 15 runs, matching the paper's "8064 protein hits".

## Design (evidence, not assumption)

* **The deposit is TMT, not iTRAQ**, although the title, the description and the record's
  `quantificationMethods` all say iTRAQ. The deposited search output is decisive: the nine
  reporter columns `126, 127N, 127C, 128N, 129N, 129C, 130N, 130C, 131` in `psm.xlsx`,
  `peptide.xlsx` and `protein.xlsx`; TMT6plex (UNIMOD:737) static on N-term and K in the Sequest
  HT configuration; workflow template `PWF_QE_Reporter_Based_Quan_SequestHT_Percolator-TMT-mouse`;
  project path `...MJ20180122077-YXC-TMT`; raw acquisition method `... - TMT10-Profile.meth`.
  TMT10plex layout with 128C unused. Labels in the SDRF are the nine TMT channels.
* **Channel -> group was decoded, not guessed.** PD names its channels `126, Control` and
  `Sample` x8 — no biology. `Detected proteins.xlsx` holds, per protein, each group's mean
  reporter ratio against channel 126. Recomputing those means from the protein-level
  `Abundances (Scaled)` reproduces the depositor's Y/H/W columns for **8064/8064** proteins at a
  median |diff| of 2e-4 (inputs rounded to 4 significant digits); of the 1680 ordered 3+3+3
  assignments it is best by two orders of magnitude (next best mean |diff| 4.9e-2).
  Result: **Y = {126,127N,127C}, H = {128N,129N,129C}, W = {130N,130C,131}**
  (`verify_channels.py`, `verify_channels.out`).
* 15 raw files are **15 fractions of one TMT mix**, not 15 experiments: identical sample prefix,
  `_1.._15` numbering, PD processed all 15 as one file entity (one `F1: <channel>` column set and
  one whole-run protein total instead of F1..F15), paper Methods 2.3 fractionates by high-pH RPLC.
  `comment[fraction identifier]` 1-15 follows the file-name suffix.
* Three channels per group -> `characteristics[biological replicate]` 1-3 with per-channel source
  names. This is the only encoding that satisfies parse_sdrf's `(source name, assay name)`
  uniqueness rule; see limitations for the competing reading (label replicates of one fish).
* Two design axes, two factors: `factor value[phenotype]` (yellow / black skin) and
  `factor value[strain or breed]` (Jinbian carp / wild common carp). No factor level merges the
  axes: the three groups are (yellow, Jinbian), (black, Jinbian), (black, wild).

## Parameter evidence

| value | source |
|---|---|
| Q Exactive (MS:1001911) | raw `Bb02YXC_bjhb1_1.raw` bytes 0-1 MiB, UTF-16 block "Q Exactive - Orbitrap MS". The deposit's `InstrumentList` is MS:1001837 "iTRAQ quantitation analysis" — a quantification term, not an instrument. |
| DDA (PRIDE:0000627) | raw `InstrumentSetupMethod`: ScanEvent 1 Full MS 350-1300 at 70,000; ScanEvent 2 TopN20 dd-MS2, isolation 2.0 m/z, dynamic exclusion 18 s. |
| HCD = beam-type CID (MS:1000422) | ScanEvent 2 `Fragmentation_HCD EnergyType="normalized" 30` (collision cell); PSM `Activation Type` = "HCD (High Energy Collision Dissociation)" 109,904/109,904; PD Reporter Ions Quantifier filters HCD. Single dissociation column — no second activation type in the deposit. |
| 30 NCE | raw method summary `(N)CE / stepped (N)CE  nce: 30`; not stepped. |
| Trypsin (MS:1001251) | PD Sequest HT `Enzyme Name="Trypsin" CleavageSites="KR" CleavageInhibitors="P"`; record prose "modified trypsin". |
| 20 ppm / 0.02 Da | PD Sequest HT settings in the `.pep.xml` processing log. |
| Carbamidomethyl C fixed (UNIMOD:4) | PD static modification #1 (`UnimodAccession=4`, 57.02146); PSM tokens `C1..C14(Carbamidomethyl)`. Overrides the deposit's `ModificationList = MS:1002864 "No PTMs"` because the deposited search output carries the token. |
| Oxidation M variable (UNIMOD:35) | PD dynamic modification #1. |
| Acetyl protein N-term variable (UNIMOD:1) | PD dynamic protein-terminus modification, `PositionType=Protein_N_Terminus` -> `PP=Protein N-term`. |
| TMT6plex fixed K and Any N-term (UNIMOD:737) | PD static modifications #2 and the peptide-N-terminus static mod; every PSM carries `N-Term(TMT6plex)`. |
| hpHRP (PRIDE:0000564) | paper 2.3 / record: high-pH RPLC, pH 10, C18 2.1x150 mm, Acquity UPLC. |
| DTT / IAA | record 2.2 (10 mM DTT 56 C 1 h; 55 mM IAM, dark 1 h). |
| Orbitrap MS2 (MS:1000484) | dd-MS resolution 35,000; PD quantifier filter "Mass Analyzer: FTMS". |

## Validation

`parse_sdrf validate-sdrf -t ms-proteomics -t vertebrates --use_ols_cache_only` exit 0 with 2
warnings (the two carp variety names are not NCBITaxon terms); `sdrf-tools structure` OK;
`sdrf-tools check --offline` CLEAN; `convert-openms -t2` SUCCESS (270 benign "no TA=" warnings for
the two PP= terminus mods); `sdrf-tools reconcile` clean; the repo CI command (parse_sdrf without
`-t`) reports "Everything seems to be fine"; the declared 1.1.0 contract validated against the
local spec registry shows 270 WARNING-level findings and no ERROR (the two strain warnings plus a
per-row ONTOLOGY_NOT_UNDER_PARENT artefact for PRIDE:0000627 under the bundled PRIDE snapshot).

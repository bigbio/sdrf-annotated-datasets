# PXD013266 — SDRF annotation report

**Status:** sandbox. Structural validation PASS; BigBio `sdrf_review.py` clean. Independent adversarial review PASS (0 blocker / 0 important / 3 minor).

**Dataset:** DIGE + nLC-MS/MS of *Trypanosoma vivax* strains TvMT1 vs TvLIEM176 (soluble protein from parasites purified from experimentally infected sheep). Lab PI Roger A. Ramirez-Barrios (Universidad del Zulia, Maracaibo, Venezuela); MS at FPP CNRS (France). Paper: Ramirez-Barrios et al., Vet Parasitol X 2019 (PMID 32904712, PMC7458391), doi:10.1016/j.vpoa.2019.100014.

**Campaign:** NordicSDRF Venezuela (Caracas / Zulia PI).

## Templates

- `ms-proteomics@1.1.0`

## Size

- **17 rows × 29 columns** (all 17 deposited `.RAW` gel-spot ID runs)
- One source per SameSpots spot ID parsed from `RRVIVAX_120626_G_X_<spot>.RAW`

## Key values

| Field | Value | Basis |
|---|---|---|
| Organism | *Trypanosoma vivax* | Title / paper / NCBITaxon:5699 |
| Organism part / cell type / disease | `not applicable` | Soluble parasite homogenate; not host tissue |
| Instrument | LTQ Orbitrap XL (MS:1000556) | Paper Nano LC-MS/MS + PRIDE |
| Acquisition | DDA top5 CID | Paper (Orbitrap MS1 + linear-trap CID) |
| Cleavage | Trypsin | Paper |
| Mods | Carbamidomethyl (C, fixed); Oxidation (M, variable) | Paper + PRIDE PTMs |
| Tolerances | 5 ppm / 0.5 Da | Paper |
| MS1 range | 400–2000 m/z | Paper |
| Label | label free sample | Excised-spot ID MS (Cy2/3/5 used only for DIGE imaging) |
| Factor | DIGE spot abundance class | Paper Results: TvMT1 higher / TvLIEM176 higher / equal intensity |

### Spot → abundance class (stated in paper)

- **TvMT1 higher:** 758, 793, 1912, 1909, 1903, 1906
- **TvLIEM176 higher:** 1919, 1979, 1986, 559
- **Equal intensity:** 1552, 1099, 985, 602, 845, 1928, 1969

Paper notes spot **1909** yielded no recoverable spectra; the raw file is still deposited and kept in the SDRF.

## Why sandbox (not annotated)

1. `characteristics[biological replicate]=1` is a required-column placeholder (same pattern as PXD013725): DIGE used LIEM 1 / LIEM 2 / TvMT1 extracts, but MS runs are spot IDs without a deposited spot→gel-replicate map.
2. Factor records the paper’s DIGE abundance class for each spot, not a single-strain MS sample identity (preparative plugs; equal-intensity spots are not strain-specific).
3. Reduction DTT (PRIDE:0000608) and alkylation IAA (PRIDE:0000599) from the DIGE gel-equilibration protocol in the paper.

## Validation

- `parse_sdrf validate-sdrf -t ms-proteomics --use_ols_cache_only` — PASS
- `.github/scripts/sdrf_review.py` — OK
- `sdrf-tools structure` — OK

## Review status

Independent adversarial review PASS (0 blocker / 0 important / 3 minor).

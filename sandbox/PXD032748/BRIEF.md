# PXD032748 — SDRF annotation report

**Status:** sandbox. Structural validation PASS; BigBio `sdrf_review.py` clean. Independent adversarial review PASS (0 blocker / 0 important / 2 minor).

**Dataset:** 2-DE / DIGE + nLC-MS/MS of *Trypanosoma cruzi* TcI epimastigotes (four strains; fast vs slow growth). Lab PI Jaime A. Costales (CISeAL / PUCE, Quito, Ecuador); MS at FPP CNRS (France). Paper: Telleria et al., Exp Parasitol 2023 (PMID 37429537), doi:10.1016/j.exppara.2023.108576 — **full text paywalled** (abstract + PRIDE protocols only).

**Campaign:** NordicSDRF Ecuador (Quito).

## Templates

- `ms-proteomics@1.1.0`

## Size

- **18 rows × 29 columns** (all 18 deposited `.raw` gel-spot ID runs)
- Filename pattern `VNV_141002_<HUMAN|TLG>_X_<spot>.raw` → source `gel_spot_<cohort>_<spot>`

## Key values

| Field | Value | Basis |
|---|---|---|
| Organism | *Trypanosoma cruzi* | Title / abstract / PRIDE NEWT:5693 |
| Organism part | cell culture | PRIDE BTO:0000214 |
| Cell type | epimastigote (BTO:0000409) | Abstract / PRIDE description |
| Disease | `not applicable` | Parasite culture proteome, not host tissue |
| Instrument | LTQ Orbitrap XL (MS:1000556) | PRIDE |
| Dissociation / MS2 analyzer | `not available` | Not stated for this PXD (no RAW method read) |
| Cleavage | Trypsin | PRIDE dataProcessingProtocol |
| Mods | Carbamidomethyl (C, fixed); Oxidation (M, variable) | PRIDE protocol |
| Tolerances | 5 ppm / 0.5 Da | PRIDE dataProcessingProtocol |
| Fractionation | 2D-PAGE (PRIDE:0000122); fraction id = spot # | DIGE/2DE protocol |
| MS1 range | `not available` | Not in abstract / PRIDE free text |
| Label | label free sample | Spot-ID MS after DIGE imaging |
| Factor | filename cohort HUMAN vs TLG | Opaque tokens from deposited names only |

## Why sandbox

1. Full paper / supplements unread (ScienceDirect paywall + Cloudflare). Cannot map spots → the four TcI strains or fast/slow clusters.
2. `HUMAN` / `TLG` filename cohorts are **opaque** (could be strain codes, search DB labels, or batch tags) — recorded as factor values from filenames, not interpreted as biology.
3. `characteristics[biological replicate]=1` placeholder (no spot→replicate map without paper).

## Validation

- `parse_sdrf validate-sdrf -t ms-proteomics --use_ols_cache_only` — PASS
- `.github/scripts/sdrf_review.py` — OK
- `sdrf-tools structure` — OK

## Review status

Independent adversarial review PASS (0 blocker / 0 important / 2 minor).

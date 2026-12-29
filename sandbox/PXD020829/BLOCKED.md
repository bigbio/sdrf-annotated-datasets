# PXD020829: blocked, TMT channel to sample map not available

Zinn et al., "Improved Proteomics-Based Drug Mechanism-of-Action Studies Using 16-Plex
Isobaric Mass Tags", J Proteome Res 2021, doi:10.1021/acs.jproteome.0c00900 (PMID 33621079).

## What the deposit holds

- 96 files (`/projects/PXD020829/files/all`): 48 `*_TMT10.raw.gz` and 48 Mascot `.dat`.
- Four TMT10 sets of 12 files each: `02888_..._P0228780`, `02888_..._P0228790`,
  `02890_..._P0228800`, `02890_..._P0228810` (B01-B12).
- Each of the 48 `.dat` headers names one of the 48 runs. All 48 searched Carbamidomethyl (C)
  and TMT6plex (K) as fixed, and Acetyl (protein N-term), Oxidation (M) and TMT6plex (N-term)
  as variable; 10 ppm, 0.02 Da, Trypsin/P, Q-Exactive, `sprot2018_human`. No SILAC
  modification appears in these headers.
- No TMTpro (16-plex) and no dynamic SILAC files are deposited, although the project text
  describes both (the submission is marked PARTIAL).

## What was tried

- PRIDE project record and protocols: no channel, temperature, concentration or set assignment.
- Europe PMC: abstract only, not open access, no supplementary files; no preprint found.
- Publisher and figshare hosts, which would carry the Supporting Information, are refused by
  this session's network settings, so the SI was not read.
- Thermo sequence-row strings at the start of one raw file per set: method file, vial
  position and instrument only; no sample or channel description.
- Mascot `.dat` headers: no sample or channel labels.

## Why no SDRF

Nothing states which TMT10 channel holds which temperature, dose or treatment, or which set is
vehicle and which is compound. A conventional temperature order, or reading it from reporter
intensities, would be a guess. It is also not stated which of the paper's experiments these
four sets are.

## What would unblock it

The article's Methods and Supporting Information (if they give the TMT10 channel layout and
tie it to sets 02888/02890 and P0228780-P0228810), or a sample sheet from the submitter.

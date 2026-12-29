# IPX0007522000 (PXD047481) — scope and provenance

`datasets/IPX0007522000/IPX0007522000.sdrf.tsv` — 60 rows x 38 columns, templates
`ms-proteomics@1.1.0` + `plants@1.1.0`, sha256 (LF) `e05e5cf8862e88a8e6891774d713a8d760ada957b3fbc552cd03fded9c430a88`.

## What the deposit is
"Mass spec results of CSN-FBP project" (subproject IPX0007522001, "LC-MS/MS results of Col and
csn1-10"), Zhejiang University, *Arabidopsis thaliana* (taxid 3702). The TMT arm of
Dong et al., Cell Reports 2024;43(1):113638 (PMID 38184853): total protein from etiolated
Col-0 and csn1-10 seedlings, TMT10plex, high-pH RP into ten subfractions, Orbitrap Fusion Lumos,
Proteome Discoverer / SEQUEST HT.

Deposit: ten vendor raws `TMT_1.raw` … `TMT_10.raw` (16.78 GB), one `Dongjie Group.pdStudy`,
one `Set of 10 files.pdResult`, three Scaffold `.sf3` (different IP-MS experiments), two XMLs.
Only the ten raws are `comment[data file]`; each is claimed by all six channels (one row per
channel x fraction, 6 x 10 = 60).

## Channel map — decoded from the deposited study, not inferred
`Dongjie Group.pdStudy`, `<Samples>` + `<Factors>` + `<QuanMethods>`:

| channel | QuanChannelId | SampleType | Factor "Sample" | Factor "Replicates" |
|---|---|---|---|---|
| 127N | 2 | Sample | Col-0 | Rep 2 |
| 128N | 4 | Control | QC | QC |
| 128C | 5 | Sample | Col-0 | Rep 3 |
| 129N | 6 | Sample | csn1 | 1 |
| 130C | 9 | Sample | csn1 | 2 |
| 131  | 10 | Sample | csn1 | 3 |

QuanMethod 27 ("10-plex") lists exactly 127N/128N/128C/129N/130C/131; 126, 127C, 129C and 130N
are not used by this run, so Col-0 replicate 1 is absent from the deposit (Col-0 = reps 2,3;
csn1-10 = reps 1,2,3).

## Search parameters (same study, configured SEQUEST HT node of the completed workflow 9570)
Enzyme Trypsin (Full), missed cleavages 2; 10 ppm precursor / 0.02 Da fragment; static
Carbamidomethyl (C) and TMT6plex (K) (+229.163); dynamic Oxidation (M) and protein-N-terminal
Acetyl, Met-loss, Met-loss+Acetyl. Workflow `PWF_QE_Reporter_Based_Quan_SequestHT_Percolator`
("HCD spectra using SequestHT"), Activation Type = HCD.

## Validation
`parse_sdrf validate-sdrf` exit 0 (one warning: "study sample" missing from its PRIDE list),
`sdrf-tools structure` OK, `sdrf-tools check --offline` CLEAN, `convert-openms` SUCCESS,
repo `sdrf_review.py` 1/1 clean, `manifest-coverage` exit 0, `reconcile` one MINOR
(record prose never names the enzyme; the study's SEQUEST node and the paper do).

## Limitations
- `download.iprox.cn` was in a TLS outage throughout; the pdStudy was recovered as a 327,132-byte
  prefix of 415,086 bytes. All values used lie inside that prefix (files, fractions, channels,
  samples, factors, search settings, activation); the unread tail is ratio/workflow boilerplate.
  No vendor raw could be read, so the instrument comes from PROXI + PX XML + paper and
  `comment[collision energy]` is `not available`.
- TMT128N is a control channel named "QC"; the deposit does not say it is a pool, so
  `characteristics[pooled sample]` is omitted and its strain / factor cells are `not available`.
- The TMT term is TMT10plex (paper) while the search labels the same +229.163 tag "TMT6plex".

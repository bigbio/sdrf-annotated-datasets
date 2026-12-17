# IPX0011584000 (PXD062712) — scope and decisions

Tranche-2 annotation, 梁锦程 campaign. Final SDRF:
`D:\github\sdrf-annotated-datasets\datasets\IPX0011584000\IPX0011584000.sdrf.tsv`
6 rows x 35 columns, sha256(lf-normalised) `f604af4b539fa63edc99adbf6f7eb98df12e42cf22335e89d93514610a8892ae`.
Templates `ms-proteomics@1.1.0` + `plants@1.1.0`.

The SDRF was repaired after review from the deposited FragPipe parameter file
(`Search_result.zip :: fragger.params`): precursor 20 ppm / fragment 0.05 Da and the
variable modification set changed. This note was then updated to match the shipped file.

## Record

* iProX IPX0011584000 / subproject IPX0011584001 (single subproject, as expected).
  The deposit's own `MS:1001919` identifier value is **empty**; PXD062712 is the campaign's
  assigned PXD and is confirmed by ProteomeCentral PROXI (same title, same species, same
  submitter Wenkai Wu / UCAS). PRIDE v3 returns 404 — an iProX-only deposit.
* Lin JL, Wu WK, ... Huang JQ. *A dirigent protein redirects extracellular terpenoid metabolism
  for defense against biotic challenges.* Nat Commun 2025. PMID 41115945, PMC12537967
  (full text read; IP-MS methods section matches the iProX `sampleProcessingProtocol` verbatim).
* Organism Gossypium hirsutum (NCBITaxon 3635). 6 vendor raws as Bruker `.d.zip`
  (DP1_GFP_1..3, WT_1..3), 1 `Search_result.zip` (Spectronaut peptide report), 1 deposit XML.
  Total 16.87 GB; the largest raw is 3.0 GB.

## Design (evidence, not assumption)

* Two genotypes, three acquisitions each: `35S::GhDP1_A1-GFP` leaf extract immunoprecipitated
  with anti-GFP Magarose beads (DP1_GFP_1..3) versus wild type treated identically (WT_1..3),
  which the protocol and the paper call "negative controls".
* Corroborated by the deposited search report: `Search_result.zip :: combined_peptide.tsv`
  carries per-run columns `DP1_GFP_1 .. WT_3 Spectral Count / Intensity / MaxLFQ Intensity`,
  i.e. exactly these six runs in a 3 vs 3 design.
* The compared variable is the genotype (presence of the tagged bait). `ms-proteomics@1.1.0` +
  `plants@1.1.0` declare **no** `characteristics[genotype]` column (`genotype` is listed in
  TERMS.tsv for single-cell / invertebrates / clinical-metadata only), so a
  `factor value[genotype]` would have been an orphan factor. The contrast is carried in
  `characteristics[strain or breed]` and mirrored by `factor value[strain or breed]`.
* `characteristics[biological replicate]` restarts at 1 in the WT arm, so it numbers within a
  condition instead of standing in for the genotype.

## Values and where they come from

| column | value | source |
|---|---|---|
| comment[data file] | the six `.d.zip` names | subproject DatasetFileList, each claimed once |
| comment[instrument] | `timsTOF Pro 2` MS:1003230 | `sampleProcessingProtocol` + paper both say "timsTOF Pro2"; the XML InstrumentList dropdown says MS:1003005 `timsTOF Pro` and was overruled as a submitter dropdown |
| comment[proteomics data acquisition method] | DDA PRIDE:0000627 | "operated in DDA-PASEF mode" |
| comment[dissociation method] | beam-type CID MS:1000422 | timsTOF = collision-cell qTOF (resonant CID MS:1000133 needs an ion trap with an Activation Q); activation is a CE ramp in the collision cell |
| comment[collision energy] | `20 eV;59 eV` | "linearly ramped from 59 eV at 1/K0 = 1.6 down to 20 eV at 1/K0 = 0.6" — the two ramp endpoints |
| comment[cleavage agent details] | Trypsin MS:1001251 | "1 µg of trypsin (Promega)", "employing Trypsin"; no P-specific rule or enzyme cfg deposited, so not Trypsin/P |
| comment[modification parameters] | Acetyl protein N-term UNIMOD:1 Variable; Oxidation M UNIMOD:35 Variable; Met-loss UNIMOD:765 Protein N-term Variable; no fixed CAM | deposited `fragger.params` (`variable_mod_01=15.9949 M`, `variable_mod_02=42.0106 [^`, `clip_nTerm_M=1`; `add_C_cysteine` commented out), which outranks the record prose that claimed fixed CAM |
| tolerances | 20 ppm / 0.05 Da | deposited `fragger.params` (`precursor_mass_lower/upper=-20/20` units ppm; `fragment_mass_tolerance=0.05` Da); the record prose's 10 ppm / 0.02 Da is stale |
| reduction / alkylation | TCEP PRIDE:0000609 / CAA PRIDE:0000600 | elution buffer "10 mM TCEP, 50 mM CAA" |
| organism part | leaf (PO:0025034) | "Leaf organs were immediately frozen" |
| developmental stage | seedling development stage PO:0007131 | **inferred** from "grown for three weeks" |
| sample type | study sample / negative control | protocol + paper call the WT arm negative controls |

## Network limits (why the raw header was not used)

`download.iprox.cn` (HTTPS only; `download.org` dead) served 80 B/s - 3.7 KB/s with frequent
connection resets. Bounded, byte-verified range reads obtained:

* `IPX0011584001.xml` (6.4 KB) and `proxi_PXD062712.json` — complete.
* `Search_result.zip` — the producer read the first 848 KB of 119 MB, enough to inflate the
  first member only (`combined_peptide.tsv`, 6.7 MB): run-level spectral counts / intensities /
  MaxLFQ for the six runs, but **no modification tokens** (plain sequences). The independent
  review later read a second range: the `fragger.params` member at local header offset
  2,085,473 (3,654 B deflate -> 10,064 B), which is the cited source for the tolerances and
  modification set in the table above, not the record prose.
* `DP1_GFP_1.d.zip` — first 1.57 MB of 3.0 GB, enough for the zip header chain: the archive holds
  the nanoElute run folder `2024-07-04_16-27-16_One-column-separation/` (column_setpoint,
  column_temperature, execution-log, flowsensor-a/b, pump-a/b_*, sample-tray, setflow-a/b).
  `analysis.tdf`, which carries the Bruker `InstrumentName`, lies deeper and was **not reached**.

No RETRY: the SDRF is complete and validated; the missing raw header affects one corroboration
only, and the instrument is named by two independent prose sources.

## Validation

parse_sdrf `validate-sdrf -t ms-proteomics -t plants --use_ols_cache_only` exit 0 (2 ontology
warnings, both values permitted by TERMS.tsv but absent from the offline OLS cache);
`sdrf-tools structure` OK; `sdrf-tools check --offline` CLEAN; `sdrf-tools score` 100/100 on all
five axes; `parse_sdrf convert-openms -t2` SUCCESS 0 warnings (2 conditions, 3 files each);
`sdrf-tools reconcile` — every value agrees with the record; repo CI `sdrf_review.py` 1/1 clean.

Reviewed and approved under the hash-bound receipt `independent-IPX0011584000-r2` at
`f604af4b539fa63edc99adbf6f7eb98df12e42cf22335e89d93514610a8892ae`; the receipt is stored in
the review gate's state, outside this repository.

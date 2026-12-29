# IPX0009047000 / PXD053097 — annotation report

**Status: ANNOTATED — approved** (hash-bound receipt `independent-IPX0009047000`). 12 rows x 32 columns.
Artifact: `datasets/IPX0009047000/IPX0009047000.sdrf.tsv`
lf-normalised sha256: `f21a2c6e1e88a81294c9e7ebc625d31f7a245f63d0d138eccf01b291b5942926`

## Study and publication

"Metaproteomics and metabonomics reveal the metabolic dysfunction of gut microbiota in the
Tibetan Minipigs with atherosclerosis". Twelve male Tibetan minipigs, ~4-5 months old, split
6 normal-control (basal diet) / 6 AS model (high-fat, high-cholesterol diet for 28 weeks);
colon contents (feces) analysed by metaproteomics. Paper: Research Square preprint,
DOI 10.21203/rs.3.rs-5878913/v1 (Europe PMC PPR971670, posted 2025-01-28). No journal version,
no supplementary tables with per-animal IDs.

Deposit: iProX IPX0009047000 / subproject IPX0009047001, PROXI PXD053097. Files: 12 vendor
`.raw` (2024-03-13, 90 min, DDA), one `maxquant_search.rar` (MaxQuant 1.6.5 output), one
PX XML. `sampleProcessingProtocol` and `dataProcessingProtocol` are empty in the record.

## STOP GATE (Step 0.5)

`git cat-file -e origin/main:datasets/IPX0009047000` → 128; `.../datasets/PXD053097` → 128;
no local directory either; `sdrf-tools curated PXD053097` → `[]`. Not previously annotated.

## Templates

`ms-proteomics@1.1.0` (MS technology) + `metaproteomics@1.0.0`.
Why metaproteomics: the study unit is the gut microbiota metaproteome of fecal samples
(paper: "explored the functions of the gut microbiota by metaproteomics"; search against a
Gut Microbiome Protein Database; 57 species / 47 genera reported). The metaproteomics sample
scheme supplies exactly the columns this deposit can support: organism, organism part,
environmental medium, microbiome source, sample name. Repo precedent for the same scheme on
host feces: `datasets/IPX0013274000/IPX0013274000.sdrf.tsv` (mouse fecal metaproteomics,
organism = the host). `ms-proteomics` still contributes the technology/comment columns and
the `characteristics[treatment]` axis. Not used: `vertebrates` (would be a second organism
layer and would not carry the microbiome columns), `dia-acquisition` (data are DDA).

## File mapping

12 rows, one per deposited `.raw`, each file claimed exactly once (verified: claimed set ==
`files.json` set, 12 unique). `maxquant_search.rar` and `IPX0009047001.xml` are not raw data
and are not `comment[data file]`. One injection per animal, unfractionated: `fraction
identifier` 1, `technical replicate` 1, `assay name` = raw file stem.

## Values and their evidence

| column | value | evidence |
|---|---|---|
| characteristics[organism] | Sus scrofa | PX XML SpeciesList (MS:1001469 Sus scrofa, TaxID 9823) and PROXI PXD053097; host species, as in repo precedent IPX0013274000 |
| characteristics[organism part] | feces | Methods 2.5 "Colon contents(faeces)"; UBERON:0001988 |
| characteristics[environmental medium] | fecal material | Methods 2.5 feacal pellet as start material; ENVO:00002003 |
| characteristics[biological replicate] | 1-6 within each arm | 12 animals, 2 groups of 6 (Methods 2.1-2.2); numbered within condition per T2 §10 |
| characteristics[sample name] | FN4, FM3, ... | the depositor's own code, field 4 of each raw name |
| characteristics[treatment] + factor value[treatment] | FN (6) / FM (6) | depositor arm code, per file in the raw names and in mqpar.xml `<experiments>`; 6+6 matches the paper's groups; **not decoded** (see limitations) |
| comment[instrument] | MS:1003028 Orbitrap Exploris 480 | all 12 raw headers carry "Orbitrap Exploris 480"; deposit InstrumentList and PROXI agree. The paper's "Q Exactive mass spectrometer" is contradicted and not used |
| comment[dissociation method] | MS:1000422 beam-type CID | raw method summary Scan Event 1: "HCD Collision Energies (%) = 28", "Collision Energy Type = Normalized" — collision-cell HCD, not resonant CID |
| comment[collision energy] | 28 NCE | same raw element, single value (not stepped), identical in all 12 headers |
| comment[proteomics data acquisition method] | PRIDE:0000627 DDA | "Data Dependent Mode = Number of Scans", "Number of Dependent Scans = 20"; paper Top20 |
| comment[cleavage agent details] | MS:1001251 Trypsin | mqpar.xml `<enzymes>Trypsin`; summary.txt Enzyme=Trypsin, max missed cleavages 2. No /P variant named |
| comment[modification parameters] | UNIMOD:4 C Fixed | mqpar.xml fixedModifications "Carbamidomethyl (C)" + summary.txt Fixed modifications, all 12 rows; variableModifications empty. Mass-residual test on peptides.txt: 8,834/8,834 peptides = unmodified + 57.021464 x nC exactly (0.0000 Da residual median; the per-nC deltas are +57.0215/+114.0429/+171.0644/+228.0859/+285.1073) |
| comment[precursor mass tolerance] | 4.5 ppm | mqpar mainSearchTol 4.5, searchTolInPpm true (first search 20 ppm) |
| comment[fragment mass tolerance] | 20 ppm | mqpar msmsParams FTMS 20 ppm = parameters.txt "MS/MS tol. (FTMS) 20 ppm"; MS2 analyzer is an Orbitrap |
| comment[ms2 mass analyzer] | MS:1000484 orbitrap | raw "Orbitrap Resolution = 15000", Centroid |
| comment[label] | label free sample | summary.txt Multiplicity 1, mqpar labelMods/isobaricLabels empty; MaxLFQ |
| comment[reduction/alkylation reagent] | DTT PRIDE:0000608 / IAA PRIDE:0000599 | Methods 2.5 (10 mM DTT, 20 mM IAA); IAA chemistry corroborated by the fixed carbamidomethyl |

## Conflicts and how they were resolved

- **Instrument.** Paper says "a Q Exactive mass spectrometer"; all 12 raw headers say Orbitrap
  Exploris 480 and the deposit's InstrumentList/PROXI agree. Raw header wins
  (MS:1003028). Disclosure: the same paragraph is the source of DTT/IAA.
- **Software.** Paper says MetaLab 2.3; the deposit contains a MaxQuant 1.6.5 search. The
  deposited search output is the record for mods/enzyme/tolerances; noted.
- **Repository `MS:1002864` "No PTMs".** Overridden by the deposited search parameter record
  (fixed carbamidomethyl) and by the mass-residual test, per the mods precedence rule.
- **"6 control and 6 feces samples"** in the deposit description is a translation slip; the
  paper and the file structure show 12 fecal samples (6 NC + 6 AS animals).
- **reconcile** reports one MINOR: cleavage agent not named in the record's (empty)
  sample-processing protocol. It is named by the search output, which is the stronger source.

## Deliberately absent

- `characteristics[disease]`: the paper's AS arm cannot be mapped onto FN/FM rows; asserting
  it on all rows (or guessing) would broadcast or invent a per-sample value.
- Age/sex: the metaproteomics scheme has no such columns and the only statement is cohort-level.

## Judgement calls a reviewer should attack

1. **`factor value[treatment] = FN/FM` rather than NC/AS.** The rule applied: an opaque arm
   code may be a factor level when a deposited field maps it to files (raw names and
   `mqpar.xml <experiments>` do, per file, 6+6), and expanding it would invent semantics no
   deposited or published field states. If a reviewer judges the abbreviations self-decoding,
   the alternative encoding is NC/AS; the file's structure would not change.
2. **`Sus scrofa` as `characteristics[organism]`.** The metaproteome is microbial and the
   deposit's species field is the host; repo precedent IPX0013274000 encodes the host for
   host-associated fecal metaproteomics, and reconcile reports no organism mismatch.
3. **4.5 ppm precursor vs 20 ppm first search.** Both are in mqpar.xml; 4.5 ppm is the main
   search the final identifications were accepted at (and what `search-params` emits).
4. **DTT/IAA from a paper paragraph that is wrong about the instrument.** Rationale: the
   chemistry is corroborated by the search's fixed carbamidomethyl; the wrong detail is the
   MS model, not the sample prep.

## Validation

- `parse_sdrf validate-sdrf` union + per template: exit 0, 3 warnings ("study sample" missing
  from the cached PRIDE list; FN/FM not in ncit/efo). Both warning classes are present in
  already-merged repo files (IPX0013274000, IPX0005847000).
- `sdrf-tools structure`: OK. `sdrf-tools check --offline`: CLEAN.
- `parse_sdrf convert-openms`: SUCCESS, 2 conditions x 6 files.
- repo CI `.github/scripts/sdrf_review.py`: `[OK]`, 1/1 clean, exit 0.
- `sdrf-tools schema-check` and `manifest-coverage`: both exit 0 (25 columns claimed, 31 claims).

## Open limitations

- The arm codes FN/FM are not decoded to NC/AS (no deposited source maps the letters).
- The paper's instrument (Q Exactive) contradicts the raw headers (Exploris 480); raw wins.
- `reconcile` reports a MINOR cleavage-agent note because the record's processing protocols
  are empty; the deposited MaxQuant search names the enzyme.
- Precursor tolerance: 4.5 ppm is the main search; the first search used 20 ppm.
- The UNIMOD terms cannot be resolved by the local OLS cache in this environment.
- No per-sample age/sex; the only statement is cohort-level.
- The metabolomics half of the study is not in this deposit; the sample-specific FASTA is
  referenced only by path.

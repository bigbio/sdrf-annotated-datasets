# IPX0010258000 (PXD057976) — scope and decisions

Tranche-2 annotation, 梁锦程 campaign. Final SDRF:
`D:\github\sdrf-annotated-datasets\datasets\IPX0010258000\IPX0010258000.sdrf.tsv`
12 rows x 32 columns, sha256(LF-normalised) `0c5db3bb6a657265cad0d72ec9432c1d80b692e64ee932baec3849166522cec5`.

## Record

* iProX IPX0010258000, one subproject IPX0010258001; PXD057976 (PROXI: hosted by iProX,
  "Unsupported dataset by repository", not in PRIDE — archive v2/v3 both 404, FTP mirror absent).
* Title "Optimizing the structural features of the dioxygenated benzo lead compound";
  subproject title "Profiling FabH-Small Molecule Interactions Using Limited Proteolysis-Mass
  Spectrometry (LiP-MS)". Submitted 2024-11-18 by Rui Wang (Shenzhen Bay Laboratory).
* No publication: PROXI says "Dataset with its publication pending"; Europe PMC returns nothing
  for the title, for "dioxygenated" AND FabH, or for either accession.
* 20 deposited files: 12 vendor `.raw` (Thermo), 1 FASTA (E. coli K-12 SwissProt TaxID 83333),
  2 FragPipe 20.0 `.workflow` parameter files, 2 ProtXML files (proteincombined/pepcombined,
  ProteinProphet format despite the `.prot.xml` name), 1 DIA-NN protein/peptide table pair,
  the subproject XML.

## Design (evidence, not assumption)

The 12 raw names carry the whole design: `{DMSO,10uMdrug}-{PK,NoPK}-FabH_Ecoli_2023121{5,6,7}.raw`.

* Two crossed axes. Compound: DMSO vehicle vs 10 µM drug. Proteolysis arm: proteinase K (LiP)
  vs no proteinase K (denatured control), which the sampleProcessingProtocol describes as one
  sample split into two aliquots.
* T2 §10 says a documented 2x2 must express both axes, so `factor value[treatment]` carries the
  four combined levels "DMSO, proteinase K" / "DMSO, no proteinase K" / "10 uM drug, proteinase K"
  / "10 uM drug, no proteinase K", each mirroring `characteristics[treatment]` cell-for-cell.
* Three runs per condition, one per acquisition date (20231215/16/17) -> `biological replicate`
  1/2/3 in date order; `technical replicate` 1 (one injection each, no re-injections). The
  protocol says "at least four replicates"; only three are deposited.
* Matrix is a purified E. coli FabH protein, so `characteristics[organism part]` is
  `not applicable` (no anatomy) and no cell-line/tissue attribute is attached.

## Acquisition: DIA (raw header, all 12 files)

Every raw embeds the same "Orbitrap Exploris 480 Method Summary" at ~86-115 kB (UTF-16LE):

* Experiment 1 `MS`: MasterScan, Orbitrap 120000, Scan Range 350-1200, profile.
* Experiment 2/4/5 `tMS2` (scan type `tMSn`): Orbitrap 30000, centroid, first mass 120,
  Isolation Window 2 m/z, `Collision Energy Mode = Stepped`,
  `HCD Collision Energies (%) = 25,30,35`, `Collision Energy Type = Normalized`,
  `Time Mode = Unscheduled`, and a "Mass List Table" of isolation windows.
* The window table is a variable-width DIA ladder, decoded by `parse_windows.py`:
  95 windows in three contiguous segments (350.000-556.000, 556.000-726.000, 726.000-1123.000),
  widths 4-30 m/z, first centre 360.0/width 20.0, last centre 1108.0/width 30.0.
  The consecutive-row identity `next = mz + (w_i + w_next)/2` is exact for all 92 pairs in
  all 12 files, which is what distinguishes a real window table from a target list.
* Declared: `comment[scan window lower limit]` 350 and `comment[scan window upper limit]` 1123
  (measured outer edges, not the MS1 350-1200 range), `comment[isolation window width]`
  `not available` (95 widths, no single number).
* Corroboration: the ProtXML `source_files` and the DIA-NN `File.Name` values both read
  `G:\data\FabH\DIA_LipMS\`; the DIA-NN report is a library-free DIA result
  (`MS2.Scan`, `Evidence`, `Mass.Evidence` columns); the FragPipe workflow has
  `diaumpire.run-diaumpire=false`, `diann.run-dia-nn=true`.

## Search parameters (deposited FragPipe 20.0 workflows + ProtXML header)

* Enzyme `stricttrypsin` (cut KR, C-term, one missed cleavage) — also `sample_enzyme` in the
  ProtXML header. `comment[cleavage agent details]` = Trypsin + Lys-C: the deposit's protocol
  names trypsin and lysyl endopeptidase for the complete digest, and `sdrf-tools reconcile`
  flags Trypsin alone as an incomplete digest.
* Fixed: Carbamidomethyl C (57.02146, `msfragger.table.fix-mods`).
  Variable: Oxidation M (15.9949, max 3) and Acetyl on protein N-terminus (42.0106 on `[^`,
  max 1). Phospho STY, pyro-Glu nQ/nE are present in the table but flagged `false` (disabled)
  and are not declared.
* Search-side token corroboration: DIA-NN `Modified.Sequence` carries `UniMod:4` on cysteines and
  `(UniMod:1)` on peptide N-termini. The repository block (`MS:1002864` "No PTMs", empty iProX
  search-parameter fields) is therefore stale and was not followed.
* Tolerances: 20 ppm precursor (`precursor_true_tolerance=20`, units ppm), 0.02 Da fragment
  (`fragment_mass_units=0`). The workflow also carries precursor_mass_lower/upper = -10/+10 ppm,
  which MSFragger applies only in `isolated` mode; this workflow is `mode=selected`.
* Dissociation: HCD -> `MS:1000422` (beam-type CID; a collision cell cannot do resonant
  MS:1000133), CE `25 NCE;30 NCE;35 NCE` in the template's multi-value stepped form.

## Templates

`ms-proteomics@1.1.0` + `dia-acquisition@1.1.0`. No organism layer: the released organism
templates are human / vertebrates / invertebrates / plants / metaproteomics, and none covers a
purified bacterial protein. 1.2.0 is not declared.

## Validation (all exit 0)

`parse_sdrf validate-sdrf -t ms-proteomics -t dia-acquisition --use_ols_cache_only` (warnings
only: four free-text treatment labels not in NCIT/EFO, one known PRIDE:0000450 parent-term
quirk), `sdrf-tools structure`, `parse_sdrf convert-openms -t2`, `sdrf-tools reconcile`
("every annotated value agrees with the deposit record"), the repository CI
`.github/scripts/sdrf_review.py`, and `sdrf-tools check --offline` (CLEAN).

## Access note

`download.iprox.cn:80` served zero bytes for 10/45/90/180 s timeouts on root and on file paths
during this run (third-party fetchers saw Cloudflare 522/521 from the same origin), while
`https://download.iprox.cn` (443) answered 206 Range requests at ~12 KiB/s. Everything above was
read over HTTPS: both workflows and the subproject XML in full, bytes 0-131071 of
proteincombined.prot.xml, 0-65535 of diann-output_pep.tsv, and 0-262143 of each of the 12 raws.

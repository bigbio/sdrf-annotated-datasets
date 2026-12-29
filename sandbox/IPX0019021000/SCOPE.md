# IPX0019021000 (PXD082844) — scope and decisions

Tranche-2 annotation, 梁锦程 campaign. Final SDRF:
`D:\github\sdrf-annotated-datasets\datasets\IPX0019021000\IPX0019021000.sdrf.tsv`
13 rows x 41 columns, sha256(lf-normalised) `1ea9597944a55741b5d7ba94d4fd48f00cadf7a2c267317cfa587d683154d426`.

## Record

* iProX IPX0019021000 / single subproject IPX0019021001; PXD082844 (PROXI: hosted by iProX,
  "Unsupported dataset by repository"; PRIDE v3 returns 404, so PROXI is the record used).
* Title: *Exogenous Asp Enhances Rice Thermotolerance: Proteomics Identifies OsASN1 as a Key
  Regulator of ASP-Derived Heat Response*. Submitter Ming Li, Hubei University.
* **No publication** (`MS:1002858` "publication pending"); PRIDE/PROXI PublicationList empty;
  Europe PMC title and phrase searches 0 hits. No Methods exist.
* Organism *Oryza sativa* (NCBITaxon:4530); organ part **leaf** (BTO:0000713).
* 13 vendor raws (1.0–1.4 GB each, ~16.4 GB), 1 search archive `Serachresult.7z` (15.1 MB,
  sha1 `afc243b7…`, verified), 1 subproject XML. `submissionType=Partial`.

## Design (evidence, not assumption)

* Group from the deposited file names, which carry cultivar, arm and time point:
  `9311_{CK,ASP,ASN}_24h_R{1,2,3}.raw`, `9311_CK_0h_R{1,2,3}.raw`, `ZH11_ASN_24h_R1.raw`.
* Three crossed axes, each a `characteristics` column mirrored by a `factor value` column:
  `strain or breed` (93-11 / ZH11), `treatment` (control / aspartate / asparagine),
  `sampling time` (0 hour / 24 hour). CK 0 h and CK 24 h stay distinct on the time axis rather
  than being merged into one treatment level.
* CK/ASP/ASN are transparent (the title and keywords name aspartate and asparagine; CK is the
  untreated arm at the same time point) and are mapped per file, so they are legal factor levels.
* R1/R2/R3 encoded as biological replicates 1/2/3; the deposit does not distinguish biological
  from technical repetition - recorded as a limitation.
* `characteristics[disease] = not applicable` (no disease arm; heat and amino-acid application
  are not diseases). `developmental stage` and `growth condition` = `not available` (no Methods).

## The deposit is partial

The search archive holds Proteome Discoverer exports for **24** runs - both cultivars x
{CK-0h, CK-24h, ASP-24h, ASN-24h} x R1..R3 - but only **13** raws are deposited. ZH11 CK-0h,
CK-24h and ASP-24h have search results and no raw; ZH11 R2/R3 likewise. The SDRF covers the 13
deposited raws only; the 11 undeposited runs are not invented.

## Parameter evidence

| value | source |
|---|---|
| Q Exactive HF (MS:1002523) | all 13 raw headers: "Method of Q Exactive HF", "Q Exactive HF - Orbitrap MS"; PX XML InstrumentList and PROXI agree. Literal model string, so HF-X / Plus are excluded. |
| DDA (PRIDE:0000627) | all 13 raw headers: "FULL MS / DD-MS² (TOPN)", ScanEvents `Deukalion.TopN.4` + `Deukalion.TopN_MsMs.4`, TopN 20, dynamic exclusion 30 s. No DIA window table in any header. |
| HCD = beam-type CID (MS:1000422), 27 NCE | all 13 raw headers: `<Fragmentation_HCD EnergyType="normalized">27` on the MS2 event and `(N)CE / stepped (N)CE  nce: 27`. Single NCE, no stepped-energy factors. No CID element. |
| MS1 scan range 350–1500 m/z | all 13 raw headers: "Scan range 350 to 1500 m/z"; XML First_mass/Last_mass. |
| Orbitrap MS2 analyzer (MS:1000484) | all 13 raw headers: dd-MS² "Resolution 15,000". |
| Trypsin (MS:1001251) | iProX **subproject** parameter block (`subProjectDetailInfo`, objectType 6, MS:1001251). Not in the project record or PROXI - hence `reconcile`'s `cleavage_agent_unsupported`, an artefact of reconciling against `record.json` only. |
| Label free (MS:1002038) | same block objectType 5 "Label free" (PRIDE:0000312); PROXI description. |
| Carbamidomethyl C **fixed** (UNIMOD:4) | PD export `Modifications` column: 12,194/12,194 C-containing peptides carry `Carbamidomethyl [C..]`, 24/24 exports. Repository `ModificationList` says `MS:1002864` - stale against the search output. |
| Oxidation M, Deamidated N/Q, Carbamyl N-term, Acetyl N-term, Gln->pyro-Glu, Met-loss, Met-loss+Acetyl (all Variable) | same `Modifications` column, 24/24 exports. `PP=` follows PD's own labels: plain `Acetyl` is any-N-term; `Met-loss` / `Met-loss+Acetyl` are protein-N-term. |
| precursor / fragment mass tolerance = `not available` | no parameter file anywhere: PD `.xlsx` export has one `Proteins` sheet and no settings block; iProX `ms1tol`/`ms2tol`/`fixedModiVal`/`variableModiVal` all empty. The raw's `DD_mass_tolerance_ppm=10` is the dynamic-exclusion matching tolerance, not a search tolerance, and is not promoted. |

## Checks

`parse_sdrf validate-sdrf` exit 0 (1 warning: `study sample` missing from its cached PRIDE list);
`sdrf-tools structure` exit 0; `check --offline` CLEAN; `score` 100/100;
`convert-openms` exit 1 on the `not available` precursor tolerance; evidence manifest valid and
`manifest-coverage` exit 0. Full log: `scratchpad/IPX0019021000/IPX0019021000.validation.txt`.

## Limitations a reviewer should weigh

1. No publication, so growth condition / developmental stage / demographics are `not available`.
2. Partial deposit: 24 search runs vs 13 deposited raws.
3. R1-R3 as biological replicates is an inference (deposit silent).
4. `leaf` and Trypsin rest on submitter controlled fields alone.
5. Tolerances `not available`; `convert-openms` fails on that sentinel.
6. Repository `MS:1002864` contradicts the search output and is treated as stale.
7. Step 0.5 gate evaluated against local `origin/main` 02d915e9 (2026-12-16) because github.com:443
   was unreachable; no `datasets/IPX0019021000` and no `datasets/PXD082844` at that ref.
8. UNIMOD:5/28/765/766 are not resolvable in this OLS; online `check` may report the documented
   `UNIMOD_KNOWN` false positive, `check --offline` stays CLEAN.

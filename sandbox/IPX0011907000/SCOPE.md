# IPX0011907000 (PXD063749) — scope and decisions

Tranche-2 annotation, 梁锦程 campaign. Final SDRF:
`D:\github\sdrf-annotated-datasets\datasets\IPX0011907000\IPX0011907000.sdrf.tsv`
12 rows x 35 columns, sha256(lf-normalised) `5a533f48f7956b2b962e985f6906546f1be9ba26695e9c0e0d6b777029dba445`.

## Record

* iProX IPX0011907000 / single subproject IPX0011907001 "Glycoproteome"; PXD063749 is the
  ProteomeXchange identifier (iProX `DatasetIdentifier` with an empty value; declared as
  PXD063749 in the paper's Data availability). PRIDE `projects/PXD063749` returns **404**;
  ProteomeCentral PROXI returns the full record.
* Fu B, … Lu H, Zhang Y. *Large-scale serum N-glycomics tracks N-glycosylation dynamics in
  hepatocellular carcinoma progression and enables early diagnosis.* Nat Commun 2026,
  PMID 41559085, **PMC12923677**, doi 10.1038/s41467-026-68579-4. Full text (JATS XML) used.
* 13 deposited file entries: **12 vendor raws** (`20241224-LXJ-Nglyco-{C,H,M,Y}_{1,2,3}.raw`,
  1.1–1.4 GB each) + `glycopeptides.list` (MS:1002849, search output) + the iProX XML.
  Only the 12 raws are `comment[data file]`; the `.list` is the pGlyco3 result table.

## Design (evidence, not assumption)

* The deposition is the **glycoproteomics arm** of the study: "orthogonal N-glycoproteomics and
  proteomics analyses in DDA acquisition mode on a subset of the GZ-I cohort (n = 120, 30 per
  group)" (Results). The proteomics (timsTOF Pro) and MALDI-TOF glycomics arms are **not**
  deposited under this accession.
* 12 runs = **4 group pools x 3 technical replicates**. The paper calls them "the pooled HC
  sample" and "three technical replicates for each group"; no biological replication exists
  within a pool, so `characteristics[biological replicate]` = 1 throughout.
* Pool code -> study arm is **deposited per-file**, not inferred from column order. The
  depositor's own analysis code
  (`https://github.com/fubin1999/HCC-N-glycome/blob/main/src/glycopeptides/glycoproteomics.Rmd`,
  cited in *Code availability*, doi 10.5281/zenodo.17773234) reads the deposited
  `data/pooled/glycopeptides.list` and does
  `case_match(group, "H" ~ "HC", "M" ~ "CHB", "Y" ~ "LC", "C" ~ "HCC")`.
  The same mapping is reproduced per `raw_sample` in `data/cohort_GD1/plates.csv` +
  `data/cohort_GD1/chosen_samples.csv` (C = HCC 310, H = HC 59, M = CHB 101, Y = LC 112) and is
  consistent with the clinical.csv marker profile of each series (HCC AFP median 20.7 vs 3.0 in
  every other series; HCC age 57 vs 47–55).
* `characteristics[pooled sample]` = `pooled`, `[sample type]` omitted (redundant), `[age]` and
  `[sex]` = `pooled` — each pool mixes 30 donors of both sexes (HCC 279 M / 31 F, HC 53/6,
  CHB 91/10, LC 101/11).

## Parameter evidence

| value | source |
|---|---|
| **Orbitrap Eclipse** (MS:1003029) | raw method summary, all four pools: `Orbitrap Eclipse Method Summary`, creator `THERMO-K5HV65PV\eclipse`; paper "Thermo Scientific Orbitrap Eclipse Tribrid". The iProX `InstrumentList` says **Orbitrap Fusion (MS:1002416)** and is overridden by the raw header. |
| **HCD = beam-type CID** (MS:1000422) | raw Scan Event 1: `ActivationType = HCD`, `Collision Energy Type = Normalized`, Orbitrap detector; paper "(7) fragmentation method: HCD". |
| **CE = `20 NCE;30 NCE;40 NCE`** | raw: `Collision Energy Mode = Stepped`, `Collision Energies (%) = 20,30,40`. Absolute stepped values are encoded as listed. The paper's "37%" belongs to a different method version and is overridden. |
| **Trypsin** (MS:1001251) | paper Methods: "digestion: trypsin with 2 max miss cleavages". No `Trypsin/P` and no cleavage inhibitor, so not MS:1001313. |
| **Carbamidomethyl C Fixed (UNIMOD:4)** | paper "(3) fixed modifications: Carbamidomethyl on Cys"; the deposited pGlyco3 output carries **15,068** `Carbamidomethyl[C]` residue tokens. |
| **Oxidation M Variable (UNIMOD:35)** | paper "(4) variable modifications: … Oxidation on Met"; **1,093** `Oxidation[M]` tokens in the search output. |
| **Acetyl Protein N-term Variable (UNIMOD:1)** | paper "(4) variable modifications: Acetyl on protein *N*-terminal" — the paper names the specificity, so `PP=Protein N-term`. |
| DDA (PRIDE:0000627) | raw `Data Dependent Mode = Cycle Time`, ddMSnScan events; paper "data dependent acquisition (DDA) mode". |
| 4 ppm / 20 ppm | paper Methods items (8) and (9). |
| MS1 350–2000, MS2 120–2000, charge 2–6, ms2 analyzer orbitrap | raw method summary. |

The iProX `ModificationList` says `MS:1002864` ("No PTMs are included in the dataset"). It is
stale: the deposited search output names all three modifications, so the search-side tokens win
(brief §4, IPX0009397000 rule).

## Deliberate omissions

* **No glycan UNIMOD term.** pGlyco3 searched a human N-glycan *database*, not a single residue
  modification; declaring `UNIMOD:43 HexNAc` would misstate the search. The declared set is
  exactly the paper's three modifications — not half of it.
* **FAIMS not encodable.** Each run acquires two experiments at compensation voltages −45 and −65 V
  (`FAIMS Mode = Standard Resolution`); ms-proteomics@1.1.0 has no column for a FAIMS CV.
* `characteristics[cell type]`, `[ancestry category]`, `[developmental stage]` omitted (optional,
  no evidence).

## Validation

`parse_sdrf validate-sdrf` (ms-proteomics + human, `--use_ols_cache_only`) exit 0; `sdrf-tools
structure` exit 0; `sdrf-tools check --offline` CLEAN; `sdrf-tools score` 94/100; pinned local
spec `SchemaRegistry` ms-proteomics@1.1.0 + human@1.1.0: **0 errors**, 12 warnings that
`PRIDE:0000627` is "not under parent PRIDE:0000659" (OLS-cache artefact; DDA is that term's
child in the spec and 864,981 approved rows use the same encoding); `convert-openms` SUCCESS
(1 expected "no TA=" warning for the PP-only Acetyl entry); repo CI
`.github/scripts/sdrf_review.py` → `[OK]`, "1/1 clean".

`reconcile` findings, both answered from the record:

* `MAJOR disease_with_control_arm_in_record` — the checker samples only the first row's disease
  value. The file carries all four levels, including `normal` for the HC pool.
* `MINOR cleavage_agent_unsupported` — `record.json`'s protocols are empty strings; the paper's
  Methods names trypsin, which is the cited source.

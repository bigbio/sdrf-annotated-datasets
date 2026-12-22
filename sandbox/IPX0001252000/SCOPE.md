# IPX0001252000 (PXD010464) — scope and decisions

Tranche-2 annotation, 梁锦程 campaign. Final SDRF:
`D:\github\sdrf-annotated-datasets\datasets\IPX0001252000\IPX0001252000.sdrf.tsv`
54 rows x 28 columns, sha256(lf-normalised) 771db578fe46883e5c3fb548d460ac4631a71db8d904ed02ec7f594ec3887eaa.

## Record

* iProX IPX0001252000 / subproject IPX0001252003; PXD010464 (PROXI: hosted by iProX, "Unsupported dataset by repository"; not in PRIDE).
* Wang B, Yang L, Zhang Y, Chen S, Gao X, Wan C. *Investigation of the dynamical expression of
  Nostoc flagelliforme proteome in response to rehydration.* J Proteomics 2019;192:160-168.
  PMID 30189322, doi 10.1016/j.jprot.2018.08.019. Paywalled; abstract + four Elsevier
  supplementary files used.
* Organism Nostoc flagelliforme str. Sunitezuoqi (NCBITaxon:676037), the same strain as the dessert
  cyanobacterium papers of this lab. 9 vendor raws (Q Exactive Plus, 130-min single-column
  DDA_iTRAQ method, 2017-12-02), 3 RAR search-output bundles, 1 FASTA, 1 XML.

## Design (evidence, not assumption)

* 9 runs = 3 biological samples x 3 technical repetitions. The paper's SI (`mmc2.xlsx`) has nine
  sheets `B1_T1..B3_T3`, footnoted "B1_T1 means first technical repetition of the first biological
  sample"; `mmc1.docx` (Figure S1) says "three different biological replicates".
* Each run is an iTRAQ 8-plex carrying **six** labelled samples in channels 115, 116, 117, 118, 119,
  121 (abundance-column headers of every `mmc2` sheet). Channels 113/114 are never reported.
* Channel -> sampling time was **decoded arithmetically**, not taken from column order:
  for every one of the nine sheets, log2(channel/115) across ~1,200 proteins correlates with the
  paper's own per-time-point ratios (`mmc3.xlsx`, BR1/BR2/BR3 columns) at r = 0.85-0.93 for exactly
  one time point: 116=0.5 h, 117=3 h, 118=8 h, 119=15 h, 121=24 h, with 115 = the 0 h reference
  (the 113-DEP sheet carries 0 h fixed at 1). Numbers in `channel_map_check.json`.

## Parameter evidence

| value | source |
|---|---|
| Trypsin (MS:1001251) | iProX **subproject** parameter block (`subProjectDetailInfo` objectType 6). The project-level record and PROXI do not carry it - this is why `reconcile` reports `cleavage_agent_unsupported`; the finding is an artefact of reconciling against `record.json` only. |
| Carbamidomethyl C fixed (UNIMOD:4) | same block objectType 7 MOD:00397 "iodoacetamide derivatized residue"; PROXI ModificationList repeats MOD:00397. No MS:1002864. |
| iTRAQ8plex fixed K + any N-term (UNIMOD:730) | MOD:01526 in both; iProx project text "iTRAQ Reagent-8plex Multiplex Kit". |
| Q Exactive Plus (MS:1002634) | raw header: "Method of Q Exactive Plus", "Q Exactive Plus - Orbitrap MS". Deposit dropdown says Q Exactive (MS:1001911); raw outranks it. |
| HCD = beam-type CID (MS:1000422), 32 NCE | raw `InstrumentSetupMethod`, ScanEvent 2 `Deukalion.TopN_MsMs.3`, `<Fragmentation_HCD EnergyType="normalized">32`. No CID element. |
| DDA (PRIDE:0000627) | method file `DDA_iTRAQ_120min_gradient_onecolumn_WB_20171010.meth`, TopN 20 dd-MS2. |
| material type `cell` | subproject block BTO:0000214 "cell culture". |
| sampling time 0/0.5/3/8/15/24 hour | `mmc3.xlsx` time-point sheets + decode above. |

## Sentinels

* `comment[precursor mass tolerance]` and `comment[fragment mass tolerance]` = `not available`.
  The only source is the Proteome Discoverer `.msf` inside `iTRAQ_FC_*.rar`; the archive is RAR5
  with per-member compression (member 1 = 337,184,927 packed / 562,003,968 unpacked, method 3).
  download.iprox.cn throttled to ~4 KB/s per IP and then refused connections, so the member is
  unreachable. 8,607 repo SDRFs ship the same sentinel. `parse_sdrf convert-openms` fails on it.
* `characteristics[organism part]` and `[disease]` = `not applicable` (prokaryote; no disease arm).
* No dynamic modification is claimed - no deposited or published source names one.

## Template

`ms-proteomics@1.1.0` alone. There is no organism layer for a cyanobacterial pure culture: human /
vertebrates / invertebrates / plants are wrong, metaproteomics is for microbiome and environmental
samples. Repo precedent for bacteria (and for *Nostoc flagelliforme* itself, IPX0005195000) is
ms-proteomics alone. This is the one place where "exactly one organism layer" cannot be satisfied:
no organism layer applies, and adding one would assert a false sample category.

## Files claimed

All nine deposited vendor raws, each in six channel rows (one per labelled sample). The 3 RAR
search-output bundles, the FASTA and the subproject XML are not `comment[data file]`.

## Validation

`parse_sdrf validate-sdrf --use_ols_cache_only` exit 0 (one warning: "study sample" absent from the
offline OLS cache - it is a PRIDE:0000895 child and used throughout the repo); `sdrf-tools structure`
OK; `sdrf-tools check --offline` clean; `sdrf-tools reconcile` one MINOR (explained above);
`parse_sdrf convert-openms` fails on the tolerance sentinel only. Details in
`IPX0001252000.validation.txt`.

# IPX0005847000 (PXD039910) — scope and decisions

Tranche-2 annotation, 梁锦程 campaign. Final SDRF:
`D:\github\sdrf-annotated-datasets\datasets\IPX0005847000\IPX0005847000.sdrf.tsv`
12 rows x 34 columns, sha256(lf-normalised) `e2c332ba92ecc6842eb3038f86cf647d50db63ee91a176b1e93a0c8a837ce22e`.

## Record

* iProX IPX0005847000, one subproject IPX0005847001 ("proteomic secretome profiling"); PXD039910
  (PROXI: hosted by iProX, "Unsupported dataset by repository"; PRIDE has no such project — 404).
* He F, Jiang HW, Peng C, Wang TT, Xiao R, Chen M, Song N, Du Z, Wang H, Ding X, Shao Y, Fang J,
  Zang Y, Hua R, Li J, Ding K. *Hepatic glucuronyl C5-epimerase combats obesity by stabilising
  GDF15.* J Hepatol 2023;79(3):605-617. PMID 37217020, doi 10.1016/j.jhep.2023.05.011.
  **Subscription only** — no PMC record, no open-access PDF, no supplementary file reachable. Only
  the abstract (Europe PMC) could be used; the deposit's own experimentprotocol/informaticsprotocol
  carry the Methods.
* Organism *Mus musculus* (NCBITaxon:10090). 12 Thermo `.raw` (~17.9 GB) + `result.zip` (MaxQuant
  output, 263 MB) + `IPX0005847001.xml`. All 12 raws are one 2019-12-13 Q Exactive HF batch.
* Search: MaxQuant 1.6.7.0, mouse UniProt Aug-2019, carbamidomethyl C fixed, oxidation M and
  protein N-term acetylation variable, Trypsin/P, 2 missed cleavages, 1% FDR, LFQ.

## Design

* 12 runs = 4 deposited arms x 3 replicates: `CT1-3`, `NC1-3`, `siRNA1607_1-3`, `siRNA278_1-3`.
  Each run is one sample (label free, single-shot), so biological replicate = the index and
  technical replicate = 1.
* **The arms stay as deposited codes.** Neither the deposit prose nor the abstract says what CT and
  NC stand for, and the publication cannot be read; expanding them ("control", "negative control
  siRNA") or naming the siRNAs' target (Glce) would be the IPX0017969000 failure mode — assigning
  meaning to codes. `characteristics[treatment]` and `factor value[treatment]` therefore hold
  `CT | NC | siRNA1607 | siRNA278` verbatim.
* Sample identity: the abstract names "mouse hepatocytes" (that is where the secretome came from),
  so `cell type = hepatocyte` (CL:0000182), `material type = cell`, `organism part = liver` (a
  definitional derivation from hepatocyte — flagged by reconcile as a MAJOR, answered in the
  manifest). No cell line is asserted: the deposit never names one, and the paper's full text is
  closed.
* `disease` is `not available`: the project's DOID:9970 obesity is a whole-organism disease and
  these samples are cultured cells.

## Technical values and where each came from

| column | value | source |
|---|---|---|
| instrument | Q Exactive HF MS:1002523 | iProX `msDetail` title+titleId, PROXI `instruments`, experimentprotocol |
| acquisition | DDA PRIDE:0000627 | experimentprotocol "operated in data-dependent mode … 20 data dependent MS/MS scans" |
| dissociation | beam-type CID MS:1000422 | experimentprotocol "fragmented by HCD" |
| collision energy | `27% NCE` | experimentprotocol "NCE of 27%" (single value, not stepped) |
| cleavage agent | Trypsin/P MS:1001313 | iProX parameter slot objectType 6 `MS:1001313`; informaticsprotocol "Trypsin/P … two missed cleavages" |
| label | label free sample | parameter slot objectType 5 `PRIDE:0000312`; "LFQ intensity" |
| mods | CAM C Fixed, Ox M Var, Acetyl Protein N-term Var | informaticsprotocol names all three |
| reduction / alkylation | DTT / IAA | experimentprotocol (reagent names) |
| tolerances | `not available` | no source states them; `result.zip` unreadable (host down) |

## What could not be read

`download.iprox.cn` / `.org` were down for the whole run: 16 probe rounds over 8 minutes on
`/IPX0005847000/IPX0005847001/IPX0005847001.xml` returned TLS-handshake timeouts, connection resets
or HTTP 502 with **zero body bytes** every time (`host_probe.log`). So no vendor header was parsed
and `result.zip` (MaxQuant `parameters.txt`, `summary.txt`, peptides) was never opened.

Consequences: (a) the dissociation/CE/instrument values rest on the deposit's own prose rather than
on a raw header — all four are *positive* values the deposit names explicitly, not inferred from the
instrument model; (b) the fixed-mod mass-residual test could not be run, so CAM Fixed rests on the
informaticsprotocol sentence that names it; (c) tolerances are sentinels, and therefore
`convert-openms` exits 1.

## Known advisories

* `parse_sdrf`: 4 warnings — the `characteristics[treatment]` codes are not NCIT/EFO terms.
* `sdrf-tools reconcile`: `cleavage_agent_contradicted` + `cleavage_agent_incomplete` (its keyword
  match reads "trypsin" from the wet-lab sentence; the deposited parameter slot and the
  informaticsprotocol both say Trypsin/P) and `organism_part_from_cultured_material` (see above).
* Pinned-1.1.0 validator: PRIDE:0000627 ancestry warning from the local OLS cache; OLSv4 confirms
  PRIDE:0000659 is an ancestor.

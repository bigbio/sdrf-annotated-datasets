# IPX0014574000 (PXD071746) — scope and decisions

Tranche-2 annotation, 梁锦程 campaign. Final SDRF:
`D:\github\sdrf-annotated-datasets\datasets\IPX0014574000\IPX0014574000.sdrf.tsv`
**6 rows x 30 columns**, sha256(lf-normalised) `4dbb23180afd974149bb048ace627b1c7bb2ff4a6cb18559b19197764f975d39`.

## Record

* iProX IPX0014574000 / one subproject IPX0014574001 "plastic degradation"; PROXI mirror carries
  `PXD071746` (identical XML). PRIDE has **no** record for PXD071746 ("The project accession is not
  in the database"); `DatasetIdentifier` `MS:1001919` is empty, `PublicationList` =
  `MS:1002858` "Dataset with its publication pending".
* Title "Multi-Omics and Molecular Simulations Reveal Degradation Mechanisms"; description
  "Polystyrene (PS) is one of the most difficult plastics to degrade …". Organism
  **Cupriavidus necator N-1** (MS:1001469, NCBITaxon 1042878). Instrument **Orbitrap Astral**
  (MS:1003378).
* Deposited files: 6 Thermo `.raw` (MS:1002846) + 1 Spectronaut `.sne` (MS:1002849 search output,
  2,261,570,808 B) + the subproject XML. Total 18.34 GB.
* Paper: not identified. The nearest abstract-level candidate (Cupriavidus sp. CP313, PS-CP vs
  PS-BES, doi:10.1016/j.jhazmat.2026.142429, 2026) is closed access, carries no accession and was
  **not** used for any value.

## Design (evidence, not assumption)

* Six runs, each one sample, each one injection: `If20ZSJ_cP1_7`, `cP2_8`, `cP3_9`, `CKP1_10`,
  `CKpP2_11`, `CKP3_12` (trailing digit = acquisition order 7-12).
* No sample sheet, layout or metadata file is deposited. The `.sne` header proves the search covered
  **12** runs — `QP1_1, QP2_2, QP3_3, eP1_4, eP2_5, eP3_6, cP1_7, cP2_8, cP3_9, CKP1_10, CKpP2_11,
  CKP3_12` ("12 valid runs added") — so the deposit is the `c…`/`CK…` subset of a four-code design.
  The missing six runs are not samples of this deposit and no claim depends on them.
* Because the code meanings (c / CK / Q / e) are nowhere stated, no `factor value[...]` column was
  created and no phenotype/treatment was asserted. Repo CI advisory `no_factor_value` (1) is
  expected. Group information is carried only by the deposited run code in `source name`.
* `characteristics[biological replicate] = 1` on every row: six distinct deposited runs, no
  replicate relationship stated. `comment[technical replicate] = 1`, `comment[fraction identifier]
  = 1` (single 8-min single-shot run, no fractionation).

## Parameter evidence

| value | source |
|---|---|
| Orbitrap Astral (MS:1003378) | iProX `InstrumentList` **and** every raw header ("Orbitrap Astral Method Summary", UTF-16LE at byte ~981 k of all six raws). |
| Astral MS2 analyzer (MS:1003379) | raw DIA scan event `Detector Type = Astral` (MS1 event: `Detector Type = Orbitrap`, 240 000). |
| DIA (PRIDE:0000450) | raw `Experiment Name = DIA` / `Scan DIAScan`; `.sne` log "Searching DIA with Pulsar". |
| HCD = beam-type CID (MS:1000422), 25 NCE | raw DIA scan event `HCD Collision Energies (%) = 25`, `Collision Energy Type = Normalized`; no CID/ETD element, no stepped-CE element. |
| DIA windows 380.422805 – 980.695655, width 2.0009095 | raw **Mass List Table**, 300 rows, indices 381…979 step 2, contiguous, uniform 2.0009095 width; identity `next = mz + (w_i+w_next)/2` exact on 299/299 adjacent pairs; identical table (md5 `fe14abe5…`) in all six raws. Not the MS1 `Scan Range (m/z) = 380-980`. |
| Trypsin/P (MS:1001313) | `.sne` embedded Spectronaut settings: `DigestRuleProperty VALUES{Trypsin/P}`, `Digest Type = Specific`, `Missed Cleavages = 2`. iProX does not describe the digest - `reconcile` flag `cleavage_agent_unsupported` is expected and answered by this source. |
| Carbamidomethyl C fixed (UNIMOD:4) | `.sne` settings: `Carbamidomethyl (C)` under **Fixed Modifications** ("sequences will always be searched with these modifications"). |
| Oxidation M var (UNIMOD:35), Acetyl Protein N-term var (UNIMOD:1) | `.sne` settings: `Variable Modifications: Acetyl (Protein N-term), Oxidation (M)`. `PP=Protein N-term` follows Spectronaut's own label, not the PEAKS/peptide-N-term convention. |
| label free (MS:1002038) | raw `TMT = Off`, `Multiplex Ions Enabled = False`; no TMT/iTRAQ/SILAC token in the search log. |
| precursor / fragment tolerance `not available` | Spectronaut MS1/MS2 tolerance strategy = **Dynamic** (correction factor 1); no numeric ppm/Da exists and the log records no calibrated value. |

## Traps pre-empted

* `ModificationList` = `MS:1002864` "No PTMs are included in the dataset". A deposited
  search-parameter record exists and contradicts it (fixed CAM + two variable mods), so the
  settings tree wins; no mod was dropped to honour the repository field.
* `download.iprox.org` times out; `download.iprox.cn` over **HTTPS** serves (HTTP :80 stalls).
  Every byte was fetched with ranged reads; the six window tables, the six method summaries and the
  `.sne` gzip member are complete for what was read.
* The `.sne` is not opaque: after the plaintext header (experiment name + 12 run names) a **gzip**
  member starts at byte 550 and decompresses to the Spectronaut 19.9.0.0 processing log and the
  full analysis-settings tree. Only the first ~2 MiB of the archive (843,828 B of log) were pulled;
  that was enough to reach the digestion/modification block, but not the peptide-level reports
  (never deposited).

## Open items for the reviewer

1. No sample sheet ⇒ no factor value and no phenotype (advisory `no_factor_value`).
2. `not available` tolerances make `parse_sdrf convert-openms` stop — the already-approved
   `datasets/IPX0008622000/IPX0008622000.sdrf.tsv` fails identically.
3. The paper is unconfirmed and paywalled; nothing in the SDRF comes from it.
4. Six of the twelve searched runs are undeposited; only the six deposited raws are annotated.

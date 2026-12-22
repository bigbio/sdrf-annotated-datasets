# IPX0003819000 / PXD030229 — annotation scope

| field | value |
|---|---|
| iProX project | IPX0003819000 (one subproject, IPX0003819001) |
| ProteomeXchange | PXD030229 (announceDate 2021-12-08, iProX-hosted) |
| Title | Label-free proteomic assay about Sertoli cells form mice |
| Subproject title | Proteomics and metabolomics study on effect of bvfA gene in Brucella abortus S19 in infection Sertoli cells |
| Publication | Jia F, Yang J, Wang Y, Liu J, Zhou X. Proteomics Clin Appl 2025;19(1):e202300231; PMID 39512196; DOI 10.1002/prca.202300231 (subscription; no PMC full text, no supplements) |
| Sample | TM4 mouse Sertoli cell line (Cellosaurus CVCL_4327), infected with Brucella abortus S19 derivatives, MOI 100, 12 h |
| Raw files | 9 Thermo `.raw` (CL09JF_{Pb,Pc,Ps}_{121,122,123}.raw), ~18.37 GB total; plus CL09JF_.pep.xml, CL09JF_.prot.xml, IPX0003819001.xml |
| Search | Proteome Discoverer 2.4.0.305 — Sequest HT + Percolator, enzyme Trypsin (Full), 10 ppm / 0.05 Da, fixed CAM C, dynamic M-Ox and protein-N-term Acetyl, mouse GRCm38 FASTA, HCD |
| Instrument | Q Exactive Plus (MS:1002634) — iProX XML, PROXI and subproject record agree |
| Templates | ms-proteomics@1.1.0 + vertebrates@1.1.0 (Mus musculus) + cell-lines@1.1.0 (TM4) |
| SDRF | datasets/IPX0003819000/IPX0003819000.sdrf.tsv — 9 rows x 37 columns, sha256 (LF-normalised) abeba40545ade3496e1e23c8c0e19ca348734cca0865c2c902bd32cf9924a4b0 |
| Status | ANNOTATED, REVIEW_PENDING (independent review not run by the producer) |

## What is claimed and from where

- File→row mapping: the nine RAW-typed files as listed by the iProX file API *and* the deposit's own
  iProX XML; names never constructed.
- Organism / part / cell type / cell line / sex: Cellosaurus CVCL_4327 (Mus musculus, testis,
  Sertoli cell CL_0000216, male), corroborated by the deposit record ("Sertoli cells (TM4) from mice")
  and the paper. The iProX/PROXI `Mus <genus>` (taxid 10088) is a submitter dropdown and is superseded.
- Modifications, enzyme, tolerances, dissociation, label, acquisition: the **deposited Proteome
  Discoverer pepXML** (`CL09JF_.pep.xml`, read over HTTP Range), which names the static
  Carbamidomethyl (+57.021464 on C), Oxidation (+15.995 M), protein-N-terminal Acetyl (+42.011),
  Trypsin (Full), 10 ppm / 0.05 Da, and `activation_method="HCD"` on every spectrum_query.
- The repository `ModificationList` says `MS:1002864 No PTMs`; it is stale and is overridden by the
  search output (search-output parameters outrank the repository block).

## Deliberate gaps

- `characteristics[treatment]` = `not available` and **no factor value column**. The deposit names its
  three groups only as Pb / Pc / Ps in the file names and states "three replicates prepared for each
  group"; nothing deposited maps those letters to the parental, bvfA-deletion or complemented strain.
  Inventing per-sample arms (or shipping an all-sentinel factor column) is the failure mode this
  avoids; the repo CI reports the expected `no_factor_value` advisory.
- `comment[collision energy]` = `not available`: no deposited source names an NCE and the Thermo raw
  method block was unreachable (download.iprox.cn throttled Range responses to minutes per 64 KiB).
- `comment[ms2 mass analyzer]`, reduction/alkylation reagents: omitted rather than asserted; the deposit
  names no reagent and 0.05 Da HCD fragments only imply high-resolution MS2.
- `characteristics[strain or breed]` (`BALB/c` in Cellosaurus) was dropped: not an NCBITaxon label.

## Provenance of this annotation

Full evidence manifest + limitations: `datasets/IPX0003819000/IPX0003819000.evidence.json`
(schema-check and manifest-coverage both exit 0). Validation transcript:
`IPX0003819000.validation.txt` in the producer scratchpad
(`annotations/iprox-liang/scratchpad/IPX0003819000/`).

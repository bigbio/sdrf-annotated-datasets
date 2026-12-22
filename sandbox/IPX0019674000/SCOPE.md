# IPX0019674000 / PXD084311 — annotation scope

| field | value |
|---|---|
| iProX project | IPX0019674000 (one subproject, IPX0019674001) |
| ProteomeXchange | PXD084311 (announced 2026-09-16, iProX-hosted; PRIDE REST 404) |
| Title | Proteomic profiling of B16 melanoma cells treated with Mn(CO)5Br@Bi/Cu-TCPP and radiotherapy |
| Publication | "Dataset with its publication pending" (PROXI MS:1002858). Corroborating preprint: Research Square PPR1297834, doi 10.21203/rs.3.rs-10551593/v1 |
| Sample | Mouse B16 melanoma cell line (Cellosaurus CVCL_F936), four arms: PBS (Control), PBS+6 Gy RT, Mn(CO)5Br@Bi/Cu-TCPP (MOF), MOF+RT |
| Raw files | 12 Thermo `Astral-1_8_FPEP260115791..802-1A.raw`, ~18.00 GB total; plus all_sample_protein.xls (DIA-NN protein matrix), sample_protein.txt (deposited sample sheet), IPX0019674001.xml |
| Search | DIA-NN library search (version not deposited); prose: fixed C carbamidomethylation, N-term M excision, 2 missed cleavages, Lib.Q.Value / Lib.PG.Q.Value <= 0.01; no parameter file, no DIA-NN log |
| Instrument | Orbitrap Astral (MS:1003378) — iProX msDetail titleId, PROXI InstrumentList and the raw's own method block agree |
| Acquisition | DIA; measured Mass List Table 300 windows, outer edges 380.422805 / 980.695655, width setting 2 m/z, HCD 25% NCE |
| Templates | ms-proteomics@1.1.0 + vertebrates@1.1.0 (Mus musculus) + dia-acquisition@1.1.0 (DIA) + cell-lines@1.1.0 (B16) |
| SDRF | datasets/IPX0019674000/IPX0019674000.sdrf.tsv — 12 rows x 41 columns, sha256 (LF-normalised) d18d39af8166838937ee36ee65a266d74976f6ddd4c0922197b99ba1b440ca47 |
| Status | ANNOTATED, REVIEW_PENDING (independent review not run by the producer) |

## What is claimed and from where

- **Row map and factor**: the deposit's own `sample_protein.txt` is a 12-line sample sheet with
  `Source Name`, `Characteristics[Organism]`, `Characteristics[Organism part]`,
  `Factor Value[group]` and `Raw Spectral Data File`. It pairs Control_1/2/3 with FPEP260115791/792/793,
  RT_1/2/3 with 794/795/796, MOF_1/2/3 with 797/798/799 and MOF_RT_1/2/3 with 800/801/802. Source
  names, organism part (`cell culture`, BTO:0000214 per the iProX material object) and the four
  factor levels were copied from that sheet; nothing was reconstructed from column order or run-name
  letters. The DIA-NN matrix `all_sample_protein.xls` independently carries the same 12 sample
  columns in the same order.
- **Organism / cell line**: Mus musculus (sample sheet, iProX, PROXI). "B16 melanoma cells" with no
  subline named; mapped to the Cellosaurus exact-name entry `B16` = CVCL_F936 (mouse melanoma, skin
  origin, donor male). B16-F10 / B16-F0 are *not* named by any deposited source and were not asserted.
- **DIA windows**: measured from the raw's own UTF-16LE `Mass List Table` (byte 977,672 of the file),
  read over HTTP Range: 300 rows, first `381|380.422805-382.4237145|`, last
  `979|978.6947455-980.695655|`; ranges are contiguous (this upper = next lower on 299/299 joins) and
  the widths are 2.0009095. Measured in FPEP260115791 and reproduced byte-for-byte at the same offset
  in FPEP260115802. Per-row `comment[scan window lower/upper limit]` carry the outer edges.
- **Dissociation / CE / ranges**: the same method block names `HCD Collision Energies (%) = 25`
  (Normalized), `Scan Range (m/z) = 150-2000` for the DIA scan and `380-980` for the MS1 master scan;
  the deposit prose independently states NCE 25%, 380-980 MS1, 150-2000 MS2, 300 windows, 2 Th.
- **Modifications**: `dataProcessingProtocol` states "The fixed modification is C carbamidomethylation".
  The repository `ModificationList` says `MS:1002864 No PTMs` in both the iProX XML and PROXI; that
  block is contradicted by the submitter's own search description and was not followed. The only
  deposited search output is a protein-level matrix, so there are no residue-level tokens to outrank
  the prose. No Oxidation was asserted (no deposited source names it).

## Deliberate gaps

- `comment[precursor mass tolerance]` / `comment[fragment mass tolerance]` = `not available`: the prose
  says only that DIA-NN "automatically detected and corrected" mass deviations; no parameter file or
  log is deposited. `parse_sdrf convert-openms` consequently exits 1 — recorded, not papered over with
  an invented number.
- `characteristics[strain or breed]` = `not available` (Cellosaurus carries no breed; C57BL/6 background
  is not stated by the deposit), `characteristics[developmental stage]` = `not applicable` (cell line).
- `characteristics[biological replicate]` is the trailing index of the deposited sample names; the
  deposit does not declare the three cultures independent.
- No `comment[fractionation method]`, no `comment[ms2 mass analyzer]`: no deposited source names them.

## Provenance of this annotation

Evidence manifest: `datasets/IPX0019674000/IPX0019674000.evidence.json` (schema-check and
manifest-coverage both exit 0). Validation transcript, `samples.tsv`, `technical.tsv`, raw Range heads
and downloaded deposit files: `annotations/iprox-liang/scratchpad/IPX0019674000/`.

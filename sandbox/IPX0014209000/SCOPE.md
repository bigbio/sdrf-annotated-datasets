# IPX0014209000 / PXD070664 — scope

**Status: ANNOTATED (review pending).** One SDRF, 4 data rows x 41 columns.

## What this deposit is

iProX IPX0014209000 / subproject IPX0014209001, ProteomeXchange **PXD070664**
(PRIDE 404 — iProX-only deposit; paper's data-availability statement names PXD070664).

* Title: *Proteomics of FACS-sorted T cells from EMT-6 tumors*
* Subproject: *Proteomic profiling of murine CXCR6+ and CXCR6− CD8+ T cells*
* Organism: *Mus musculus* (NCBITaxon 10090), female BALB/c, EMT-6 mammary carcinoma
  orthotopically implanted in the right mammary fat pad
* Publication: PMID 41663428 / PMC12886787, *Nat Commun*, doi:10.1038/s41467-026-69456-3
* Deposited: 4 Bruker timsTOF Pro 2 `.d.zip` raw archives (18.33 GB), 1 Spectronaut
  protein-group report (`Protein_Report_for_iProX.xlsx.xlsx`), 1 iProX XML
* Acquisition: **diaPASEF** (DIA), nanoElute, 25 cm x 75 um x 1.9 um C18, 90 min

## Rows

| run | sample ID (SampleInfo.xml) | CXCR6 gate | treatment |
|---|---|---|---|
| CXCR6.neg1 | YAS202401240003_1_CTL2 | CXCR6-negative | isotype control IgG |
| CXCR6.neg2 | YAS202401240003_1_CTL3 | CXCR6-negative | isotype control IgG |
| CXCR6.pos1 | YAS202401240003_1_YM101_2 | CXCR6-positive | YM101 |
| CXCR6.pos2 | YAS202401240003_1_YM101_3 | CXCR6-positive | YM101 |

## Templates (pinned)

`ms-proteomics@1.1.0`, `vertebrates@1.1.0`, `dia-acquisition@1.1.0`, `oncology-metadata@1.0.0`

## Headline values and where they came from

| column | value | source |
|---|---|---|
| comment[instrument] | timsTOF Pro 2 (MS:1003230) | raw `analysis.tdf` GlobalMetadata (deposit dropdown says MS:1003005) |
| comment[proteomics data acquisition method] | PRIDE:0000450 | deposit description + paper + PASEF window table |
| comment[dissociation method] | MS:1000422 | timsTOF beam-type collision cell (method: Collision_RF 1500, CE ramp 20-59 eV) |
| comment[scan window lower/upper limit] | 360 / 1320 | measured outer edges of `analysis.tdf` DiaFrameMsMsWindows (32 windows, width 30) |
| comment[isolation window width] | 30 | same |
| comment[collision energy] | 26.92 eV;52.79 eV | measured min/max of the CE ramp |
| comment[cleavage agent details] | Trypsin (MS:1001251) | paper Methods |
| comment[modification parameters] | not available | MS:1002864 + no deposited search parameters |
| factor value[phenotype] | CXCR6-negative / CXCR6-positive | run names + paper Fig. 4G + protein report |

## Open items a reviewer should attack

1. CXCR6 gate and treatment are perfectly confounded (both CXCR6− runs are CTL, both CXCR6+ runs are YM101).
2. `characteristics[treatment]` is inferred from the SampleID abbreviation; the proteomics methods paragraph names no treatment.
3. Only CXCR6.pos1's `analysis.tdf` was decoded, but `DIAParameters.txt` is byte-identical (sha256 `d1bb648a…f69617`) in all four archives.
4. No modification is assertable: no search-parameter file, `MS:1002864` in the ModificationList, unnamed alkylating agent.
5. Organism part "mammary gland" is the orthotopic site of the tumour the cells were sorted from.

# IPX0019818000 / PXD084504 annotation scope — PARTIAL

Status: annotation covers **15 of 19 deposited vendor raw files** in two SDRFs. The four
PRMT1-AP-MS TMT10plex raw files are **withheld** because no deposited or published
channel-to-sample map exists. Independent review is pending; this producer does not
approve its own files.

## Files

- `datasets/IPX0019818000/IPX0019818000.sdrf.tsv` — Phosphorylation-MS arm, 9 rows × 43
  columns (human HepG2, DIA; EV vs FBXW7 vs F-PRMT1, 3 biological replicates each).
  sha256 (CRLF-folded) `159e7b7d9811b531565032a965f4e342cf06d38114e2ff619ee3a0eebbb4cca7`.
  Templates: `ms-proteomics@1.1.0`, `human@1.1.0`, `cell-lines@1.1.0`,
  `dia-acquisition@1.1.0`.
- `datasets/IPX0019818000/IPX0019818000-dma-ms.sdrf.tsv` — DMA-MS arm, 6 rows × 31
  columns (Mus musculus liver, label-free DDA; Sham vs PHx, 3 mice each).
  sha256 (CRLF-folded) `ab38b63b642e2dbaebd6bcbc9cb9035afa48103338138598e22cec7f8afe6c16`.
  Templates: `ms-proteomics@1.1.0`, `vertebrates@1.1.0`.

The two arms are separate files because `sdrf-tools structure` refuses mixed DDA+DIA and
the `human` / `vertebrates` organism layers are mutually exclusive. Together the two files
claim the 15 non-TMT vendor raw files exactly once; the non-raw deposit entries
(`PRMT1-AP-MS.xlsx`, `Phosphorylation-MS.xlsx`, `IPX0019818002.xml`) are not data files.

## Withheld: PRMT1-AP-MS TMT10plex arm (4 raw files)

Not annotated: `PRMT1-AP-MS-1.RAW.raw`, `PRMT1-AP-MS-2.RAW.raw`,
`PRMT1-AP-MS-3.RAW.raw`, `PRMT1-AP-MS-4.RAW.raw`.

**Reason: no channel-to-sample map.** The study labels 3 Sham + 3 PHx mouse livers with
TMT10plex and pools the 8 high-pH fractions into 4 combined fractions (paper Methods: "the
eight fractions obtained were pooled into four fractions for analysis"). The four deposited
raw files are those four fractions (original acquisition names embedded in raw headers:
`T1-1.raw` … `T1-4.raw`, 2023-01-11). The deposited Proteome Discoverer 2.2 export
(`PRMT1-AP-MS.xlsx`, Proteins sheet) quantifies six channels — `126`, `127N`, `127C`,
`128N`, `128C`, `129N` — in columns named `Abundances (Scaled): F11: <channel>, Sample`,
with `Found in Sample: [S35]…[S40] F11: <channel>, Sample`; every sample name is the
generic placeholder `Sample` and no group or mouse identity is present. The workbook has
one sheet, no hidden sample table and an empty `Modifications` column.

Sources exhausted without a map: iProX project and subproject JSON (`sampleVal`,
`fractionVal`, `sampleControlVal` empty; `groupsInfo`/`subgroupsInfo` empty); both PX XMLs
(no SampleList); PROXI PXD084504 (no sample list); PRIDE PXD084504 (HTTP 404); the paper
and Supplementary Information / Reporting Summary / Peer Review / Source Data; Fig. 2a
workflow and Fig. 2c heatmap; the deposited PRMT1-AP-MS.xlsx; and all four raw headers
(no sample/channel strings). Per the campaign rule, a channel map must be deposited or
decoded, and reconstructing it from column order is forbidden.

**What would unblock:** a deposited channel sheet or study definition assigning
`126/127N/127C/128N/128C/129N` to 3 Sham + 3 PHx mice (and confirming that the four raw
files are the four pooled fractions). Decoded technical metadata for that arm is ready
(Orbitrap Fusion Lumos MS:1002732, DDA PRIDE:0000627, HCD MS:1000422 at 38 NCE, TMT10plex
UNIMOD:737 fixed on K and any N-term, Trypsin, 10 ppm/10 ppm, HCD MS2 50K, MS1 120K
375–1500 from the raw headers; paper says cysteine alkylation static and Met oxidation /
protein N-terminal acetylation dynamic).

## Other limitations recorded in the evidence manifests

- **Phosphorylation-MS tolerances**: Spectronaut tolerances are dynamic (correction factor
  1) with no numeric value in any deposited source; `comment[precursor mass tolerance]` and
  `comment[fragment mass tolerance]` are `not available`. `parse_sdrf convert-openms` exits 1
  on this file (`Cannot read precursor mass tolerance: not available`), documented rather
  than papered over.
- **Phosphorylation-MS DIA ladder**: the UTF-16 Method Summary Mass List Table is truncated
  by the 11,264-byte buffer after the 57th complete row (partial 58th row recovered from binary records); the full 60-window ladder was decoded from
  the same header's binary mass-list records (offset-strided 731-byte records), giving outer
  edges **349.5–1500.5 m/z** with consecutive-row identity exact on 59/59 pairs (1.0 m/z
  overlap). All nine DIA raws carry the identical ladder. Stepped HCD CE is encoded as
  `31.36 NCE;32 NCE;32.64 NCE` from raw `Collision Energy 32`, stepped on, step 2 (multiplicative 32 x 0.98 / 32 / 32 x 1.02).
- **DMA-MS modifications**: no search-parameter file is deposited. Only the deposited
  ModificationList term `MOD:00429` (dimethylated residue) is asserted, mapped to
  `NT=Dimethyl;AC=UNIMOD:36;TA=R;MT=Variable` from paper/project text and Fig. 2l (SKP1 R81
  ADMA). Other fixed/dynamic mods and reduction/alkylation reagents for DMA-MS are not
  asserted because the paper delegates them to SECEM reference 23, whose MaxQuant settings
  include SILAC/dimethyl-blocking terms not evidenced as applied here.
- **DMA-MS raw vs paper conflict**: paper states 350–1800 m/z, MS2 50000, HCD 38% for both
  DDA arms; all six DMA-MS raw headers say MS1 60K / 300–1750 m/z, MS2 30K, HCD 30 NCE
  (stepped off). Raw headers used; conflict recorded.
- **Reconcile false positives on partial files**: `sdrf-tools reconcile` flags
  `labelled_annotated_as_label_free` because the shared iProX record prose mentions TMT for
  the withheld arm, and flags `organism_contradicted` on the human file because
  `record.json` prose names only mice; the PX XML SpeciesList, PROXI, paper and Cellosaurus
  name `Homo sapiens`.
- **Ontology warnings**: treatment labels on the HepG2 file are free-text construct
  combinations from Fig. 4c (not NCIT/EFO terms); `C57BL/6J` on the mouse file is a strain
  name not in NCBITaxon; `PRIDE:0000450` cached-ontology parent warning is a tool limitation
  (DIA accession required by the brief).

Working evidence and validation log:
`D:\github\sdrf-skills\annotations\iprox-liang\scratchpad\IPX0019818000\`
(`IPX0019818000.validation.txt`, `IPX0019818000.evidence.json`,
`IPX0019818000-dma-ms.evidence.json`, `IPX0019818000.report.md`).

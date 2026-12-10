# PXD038889 SDRF annotation report

## Study
Quantitative comparison of manuka and clover honey proteomes with royal jelly (Paget BW, Kleffmann T, Whiteman KE, Thomas MF, McMahon CD; PLoS One 2023;18(2):e0272898; DOI 10.1371/journal.pone.0272898; PMID 36763642; PMCID PMC9916596). The PX/PRIDE record lists the paper only as a reference line (pubmedID 0, "publication pending" in PX); the paper's abstract and Data Availability statement do cite PXD038889, so the link is correct. Apis mellifera products (honey, royal jelly), label-free, TripleTOF 5600+, SWATH-MS plus DDA pool libraries.

## Scope, evidence and decisions
sandbox. Two files, because the BigBio gate validates every declared template against the whole file and DDA runs cannot carry `dia-acquisition`:
- `PXD038889-swath.sdrf.tsv`: 114 rows x 37 columns, templates ms-proteomics + invertebrates + dia-acquisition (all v1.1.0). One row per SWATH .wiff run.
- `PXD038889-dda.sdrf.tsv`: 4 rows, templates ms-proteomics + invertebrates. The four pooled-library DDA runs.

Deposited vs annotated: PX record lists 118 .wiff + 118 .wiff.scan (companion files of the same runs) + 5 search outputs (interact.{manuka,royal,clover}.prot.xml, DIA_ProteinPilot_{CR,MR}_ProteinSummary.txt). 114 SWATH + 4 DDA = 118 runs, all annotated; `comment[data file]` is the .wiff. The FTP directory listing timed out, so the list comes from the PX PROXI record (not the cached count).

Sample design (Methods, stated): 12 manuka honeys, 6 clover honeys (3 pure, 3 blends), 8 royal jelly samples; each analysed as SWATH technical quadruplicates (manuka) or triplicates (clover, royal jelly); DDA on one pooled aliquot of each group for the spectral library. 90 min gradient for manuka and royal jelly, 60 min for clover and royal jelly.
Run -> sample mapping from file names:
- `18071_E1_SW_S{k}_{n}`: manuka S1-S12 (4 runs each = 48; sample 6 is deposited as `S6B`, numbers 72-75).
- `18115_SW_C{k}_{n}`: clover C1-C6 (3 each = 18).
- `18115_E1_SWATH_R{k}_{n}` and `18115_SW_R{k}_{n}`: royal jelly R1,R2,R3,R4,R7,R8,R9,R10 (R5/R6 not deposited), each in two sets of 3 runs = 48 runs. Total 48+18+48 = 114.
- DDA: `18071_E1_DDAnew_69/70`, `18115_Rpool_DDA_A_172`, `18115_Cpool_DDA_A_180`.
Per-sample file counts match the Methods exactly (4 for manuka, 3 for clover and royal jelly), which supports the name-based mapping.

Key values: organism Apis mellifera (NCBITaxon:7460); organism part honey (UBERON:0036016 / BTO:0000605 verified live; label written as `honey`); instrument TripleTOF 5600+ (MS:1002584, from Methods; PX/PRIDE say TripleTOF 5600, MS:1000932); trypsin, TCEP (PRIDE:0000609), IAA (PRIDE:0000599); acquisition PRIDE:0000450 (SWATH) / PRIDE:0000627 (DDA); DDA fragmentation CID (MS:1000133, stated), MS1 400-1300, MS2 100-1600 m/z; SWATH windows 315-1250 m/z (33 variable windows) -> scan window lower/upper limit. Precursor tolerance 50 ppm (X!Tandem, DIA-Umpire search). Factor value[product type] = manuka honey / clover honey / royal jelly. Technical replicate for royal jelly: 1-3 = 90 min set (`E1_SWATH`), 4-6 = 60 min set (`SW_R`), so the (source, bio rep, tech rep, fraction) key is unique. Elution conditions column records the stated gradient (90 or 60 min).

## Values left not available / not applicable
- `not available`: strain or breed (retail honey / royal jelly, breed not stated); fragment mass tolerance; isolation window width (variable-width SWATH windows, not given as one value); DDA precursor tolerance (ProteinPilot, not stated); SWATH dissociation method (stated only for DDA); gradient for the royal jelly DDA pool.
- `not applicable`: cell type, disease, material type (no fixed-list value fits a bee product).
- Free text: organism part `royal jelly` (no UBERON/BTO term exists; NCIT:C87569 and FOODON:03301033 exist but are outside the allowed organism-part ontologies). Manuka/clover brand per sample (4 manuka brands, 6 clover brands in the Methods) cannot be mapped to S/C numbers, so not annotated.
- developmental stage `adult` (EFO:0001272): from the Introduction (nurse and forager worker bees produce royal jelly and honey), applied to all rows.

## Stated vs INFERRED
Stated: sample counts, replicate counts, gradients per group, instrument, reagents, DDA/SWATH settings, tolerances.
INFERRED (why this is `sandbox`, not `annotated`):
1. `E1_SWATH_R*` = royal jelly on the 90 min gradient and `SW_R*` = 60 min (names plus .wiff.scan sizes ~2.2 GB vs ~1.1 GB, consistent with 90 vs 60 min; the paper does not name the files). The same R-number is assumed to be the same royal jelly sample in both sets.
2. DDA pool identity: `18071_E1_DDAnew_69/70` labelled manuka pool (same 18071 batch as manuka SWATH), `Rpool` royal jelly pool, `Cpool` clover pool. The paper says three technical replicates per pool, but only 4 DDA runs are deposited.
3. Modification parameters: Carbamidomethyl C (Fixed) and Oxidation M (Variable). The deposited search outputs available (protXML, ProteinPilot summaries) do not state fixed/variable; Methods say "modifications to cysteine and methionine residues" (X!Tandem) and the PX record lists iodoacetamide-derivatized and monohydroxylated residue. Applied to the DDA file too (ProteinPilot used "biological modifications" as dynamic).
4. `S6B` treated as manuka sample 6 (bio replicate 6); `B` is not explained.
5. Pools are encoded as `pooled` (sample type, pooled sample, bio replicate); the composition (all 12 manuka / 6 clover / 8 royal jelly samples) is from the Methods text, not a per-run list.

## Conflicts
- Instrument: PX/PRIDE TripleTOF 5600 vs Methods 5600+; Methods used.
- PX publication field empty/pending vs PRIDE reference line; paper verified to cite PXD038889.
- ProteinPilot/X!Tandem search settings: no deposited parameter file beyond summary text, protocol prose used.

## Validation
`parse_sdrf validate-sdrf --use_ols_cache_only` passes for each declared template on each file (OLS dependencies not installed locally, so structural check only; terms verified live in OLS). `sdrf_review.py` prints [OK] for both files.

## Review status
pending

# PXD070262 SDRF annotation report

## Study
Proteome profiling of rabies-infected and uninfected dog brain tissues, cerebrospinal fluids and serum samples (Eze et al., Proteomes 2025;13(4):66; DOI 10.3390/proteomes13040066, PMID 41441337, PMC12736986). The paper cites PXD070262 in its Data availability statement (checked in the PMC text). Nigeria, Canis lupus familiaris, timsTOF HT, dia-PASEF, Spectronaut 19 directDIA+.

## Scope, evidence and decisions
sandbox, 60 rows x 34 columns, templates ms-proteomics + vertebrates + dia-acquisition (v1.1.0), single file.

Deposited vs annotated: PX record lists 60 raw archives (`*.d.zip`, run ids 4619-4678: 20 brain (BT), 20 CSF, 20 serum (SR)) plus checksum.txt and one Spectronaut archive (`20250106_093332_20240601Ukamaka_BT_CSF_SR.sne`). All 60 runs annotated; 0 excluded. comment[data file] uses the deposited `.d.zip` names exactly. File list re-derived from the PROXI record (PXD070262 confirmed in URL and in every file URI).

- Design: 10 DFA-positive and 10 DFA-negative dogs, each sampled as brain tissue, CSF and serum; label-free, 1 run per sample, no fractions. source name = file prefix (matrix + dog tag + P/N, e.g. BT89N); biological replicate 1, technical replicate 1, fraction 1 (names unique).
- Instrument timsTOF HT (MS:1003404): PX record; paper agrees (Evosep One + timsTOF HT). Not verified from the raw .tdf (archives not opened).
- Acquisition DIA (dia-PASEF), PRIDE:0000450.
- Search (paper Methods; the .sne was not opened): trypsin/P, fixed Carbamidomethyl C, variable Oxidation M and Acetyl protein N-term. Reduction DTT 10 mM, alkylation IAA 40 mM (stated, Methods 2.6).
- Ontology terms verified live in OLS: NCBITaxon:9615 Canis lupus familiaris; UBERON:0000955 brain; UBERON:0001359 cerebrospinal fluid; UBERON:0001977 blood serum; MONDO:0019173 rabies (also MONDO:1013614 "rabies, non-human animal" exists; the general term was chosen to match the paper's wording).
- factor value[disease] = rabies / normal.

## Values left not available / not applicable
- developmental stage, sex, strain or breed: paper states none (dogs only "apparently healthy", no records); not available.
- dissociation method, precursor/fragment mass tolerance, scan window limits, isolation window width: not stated (Spectronaut "default settings"; dia-PASEF acquisition windows are not given as a single width in the text); not available.
- Optional columns (cell type, material type, ms ranges) omitted.

## Stated vs INFERRED
- STATED: matrix, species, instrument, DIA, enzyme, mods, reduction/alkylation reagents, 10 selected samples per matrix.
- INFERRED (material): the P/N suffix in the file names is read as DFA lyssavirus positive / negative. The paper never explains the lettering and lists no dog IDs. Support: exactly 10 P and 10 N tags per matrix, and the same 20 dog tags recur across BT, CSF and SR (e.g. 16P, 54P, 55N). Also the "10 selected" statement conflicts with "20 positive and 20 negative" elsewhere in the text; the 10 P + 10 N split per matrix matches the deposit.
- Disease "normal" for negatives = lyssavirus-negative by DFA in apparently healthy dogs, not a verified health status.

## Conflicts
- PX record "modifications" lists acetylated, monohydroxylated and iodoacetamide-derivatized residues; consistent with, but less specific than, the Methods (oxidation, acetyl N-term, carbamidomethyl).
- Paper says 20/group in the abstract-level description vs 10/group prepared; deposit has 10 P + 10 N per matrix.

Validation: `parse_sdrf validate-sdrf --use_ols_cache_only` run once for each of ms-proteomics, vertebrates, dia-acquisition: clean (ontology checks unavailable locally, so accessions were verified by hand in OLS); `sdrf_review.py` prints [OK].

## Review status
pending

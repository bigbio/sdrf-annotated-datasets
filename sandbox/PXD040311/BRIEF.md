# PXD040311 SDRF annotation report

## Study
Secretory proteomic responses of endometrial epithelial cells to trophoblast-derived extracellular vesicles (Muhandiram et al., Int J Mol Sci 2023;24(15):11924; DOI 10.3390/ijms241511924; PMID 37569298; PMCID PMC10418763). The paper cites PXD040311 in its data statement (PX record's linked paper verified).

## Scope, evidence and decisions
sandbox: 12 rows x 44 cols (12 RAW, label-free, 1 row per file). Templates ms-proteomics + human + cell-lines (v1.1.0), each validated against the whole file (parse_sdrf, sdrf_review.py [OK]).

Deposited vs annotated: PX record lists 12 .raw + checksum.txt + txt.zip + txtset2.zip (MaxQuant outputs, not opened). All 12 RAW annotated, none excluded. 2 EV sources x 2 time points x 3 replicates = 12.

Design (stated): human endometrial RL95-2 cells (ATCC CRL-1671) were treated with JAr (trophoblast) or HEK 293 (control) cell-derived EVs at 1e9 particles/mL in EV-depleted medium; culture supernatants collected at 0 h (immediately after adding EVs) and 24 h; "performed in triplicate on three different days". Sample = RL95-2 conditioned medium (secretome), TCA-DOC precipitated, DTT / chloroacetamide, LysC + trypsin, StageTip, 1 ug on Easy-nLC 1000 / Q Exactive Plus, top-5 DDA, 350-1400 m/z, R=70,000, HCD NCE 26. MaxQuant 1.6.15.0 / 2.0.3.0, LFQ, human + Bos taurus proteomes; CAM fixed; Met oxidation, N/Q deamidation, protein N-term acetyl variable.

Cell line: RL95-2 = CVCL_0505 (Cellosaurus live: female, 65Y, Caucasian, ATCC CRL-1671, derived from endometrium; disease NCIt C114656 endometrial adenosquamous carcinoma). Disease written as MONDO:0003556 "endometrial adenosquamous carcinoma" (verified in OLS), whereas the paper calls it "endometrial adenocarcinoma" (ATCC wording) - conflict, Cellosaurus used. Age 65Y and sex female come from Cellosaurus (donor), not the paper.

Run to sample key (file name token pattern `..._Fazeli_<n>_<0H|24H>_<HCM|JCM>_1ug.raw`):
- `<n>` = biological replicate 1-3 - INFERRED (paper: triplicate on three different days; file numbering matches 3 per group).
- `0H`/`24H` = sampling time - stated in paper, mapped from file token.
- `JCM` = JAr EV-treated, `HCM` = HEK EV-treated - INFERRED from the two EV sources in the paper (J = JAr, H = HEK; "CM" presumably conditioned medium). No key deposited.
Fraction 1, technical replicate 1 (no fractionation stated). Source name = RL95-2_<EV source>_<time>_rep<n>.

Values left not available / not applicable:
- organism part: not applicable (cell line; analysed material is conditioned medium).
- ancestry category: not available (paper silent; Cellosaurus says Caucasian, no controlled-vocabulary mapping applied).
- precursor / fragment mass tolerance: not available (Methods say "default"; mqpar not read).
- passage number, sample storage temperature: not written (not stated).

Culture medium filled from Methods (routine maintenance medium; EV-depleted medium during treatment). Reduction DTT (PRIDE:0000608), alkylation chloroacetamide (PRIDE:0000600), both verified live in OLS. Cleavage agents: Trypsin MS:1001251 + Lys-C MS:1001309 (two columns). CAM written as UNIMOD:4 (chloroacetamide gives the same +57.021 adduct).

SDRF file(s): PXD040311.sdrf.tsv. Factor values: treatment (EV source) and sampling time.

## Stated vs INFERRED, conflicts, caveats
- INFERRED: JCM/HCM -> JAr/HEK EV; file index -> biological replicate. These are why status is sandbox rather than annotated.
- Modifications, tolerances and instrument are from paper Methods and the PX record (Q Exactive Plus), NOT from the deposited MaxQuant output (txt.zip) or raw headers, which could not be range-read with the tools available. Raw-file prefix "Orbi2" is a facility tag; no conflict seen.
- The paper states one JAr-EV replicate was excluded as a PCA outlier; which run is not given, all 12 RAW annotated.
- JCM replicate 1 files (210507_04, 210507_08) come from an earlier acquisition date and different gradient tag (T95) than the rest (210826, T90); treated as ordinary replicate 1.
- EVs were added before the 0 h collection, so 0 h samples already contain the EV treatment; treatment applies to both time points.
- PX record says "No PTMs"; Methods list four modifications - Methods used.

## Review status
pending

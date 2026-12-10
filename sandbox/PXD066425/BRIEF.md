# PXD066425 SDRF annotation report

## Study
Mass spectrometry study of the adduct formed by F-ALDH with thiram (Flavobacterium sp. PL002 aldehyde dehydrogenase, purified enzyme, +/- thiram, +/- TCEP reduction, +/- trehalose stabilizer). Paper: Ftodiev et al., Methods 2026, 245:83-98, DOI 10.1016/j.ymeth.2025.10.006, PMID 41109437 (Europe PMC lists PRIDE as db cross-reference, so it does cite the deposit). Paper is NOT open access (not in PMC): Methods not read; evidence = PRIDE v3 project record (submitter sample/data protocols) + PROXI file list.

## Scope, evidence and decisions
Status: sandbox. 36 rows x 29 cols, template ms-proteomics only (purified bacterial protein, no organism/cell template fits). Validates with parse_sdrf (structural; OLS cache-only) and sdrf_review.py [OK].

Deposited vs annotated: PROXI lists 43 raw files + PeaksData.zip (search output, not opened, no FTP access). 7 `BlankccSolvA_*` solvent-blank runs have no sample and are EXCLUDED (36 sample runs annotated). Fresh blank vs sample count re-derived from the file names.

Stated (PRIDE protocols): organism Flavobacterium sp. PL002 (NCBITaxon:1897058, verified in OLS); enzyme +/- thiram (10.4 mg/L, 30 min, 25 C); lyophilised enzyme with trehalose vs a separate prep without; half of each sample TCEP-reduced (5 mM), half not; all samples 10 mM CAA; trypsin overnight; Easy-nanoLC 1200 + LTQ-Orbitrap Velos Pro, top-5 DDA; Peaks 6.0, 10 ppm precursor, trypsin, variable Cys carbamidomethyl, Asn/Gln deamidation, Met oxidation, thiram adduct +118.9863. Label free; unfractionated (fraction 1). Multiple injections of the same vial -> technical replicate = run01/run02/testinj (1/2/3; `run01B` = 1).

INFERRED (reason for sandbox): the mapping of file-name tokens to samples. `FALDH`/`ALDH3-`/`ALDH3_Trehalose` = untreated control (treatment none); `FALDH-THIRAM`/`Complex-`/`Complex_Trehalose` = thiram-incubated ("complex"); `R`/`NR` = TCEP-reduced / non-reduced. No deposited sample table; the trehalose arm is encoded in the source name only (token `Trehalose`); whether the May `FALDH*` runs were with or without trehalose is not stated. Biological replicate = 1 for all (single preparation per condition, INFERRED).

Instrument conflict: PRIDE structured field says LTQ Orbitrap Velos (MS:1001742); the protocol text says LTQ-Orbitrap Velos Pro. Used `Orbitrap Velos Pro` MS:1003096 (OLS label) from the protocol; raw headers not checked (no network).

Modifications: taken from the data-processing protocol, not from PeaksData.zip (not opened): carbamidomethyl (UNIMOD:4, Variable as stated), Deamidated N,Q (UNIMOD:7), Oxidation M (UNIMOD:35). Thiram adduct (+118.9863) has no UNIMOD entry (OLS search "thiram" in unimod empty), so it is omitted from the columns.

Left not available / not applicable: organism part, disease, cell type, material type = not applicable (purified recombinant/purified enzyme); dissociation method = not available (CID in linear trap vs HCD in orbitrap trap used by run, not stated per file); fragment mass tolerance = not available (0.5 Da ion trap vs 0.02 Da orbitrap, per-run mode unknown); reduction reagent = not applicable on non-reduced (NR) rows.

Conflicts: PRIDE instrument vs protocol (above). PRIDE `modifications` field says only "monohydroxylated residue" (ignored).

Judgement calls to attack: blank exclusion; token -> sample mapping; trehalose not captured as a column; Velos Pro choice.

## Review status
Pending (no reviewer yet).

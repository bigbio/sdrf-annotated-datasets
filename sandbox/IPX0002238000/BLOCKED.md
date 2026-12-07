# IPX0002238000 (PXD025813)

BLOCKED: the 164 runs are a method-optimization series whose replicate/fraction design is not
defined anywhere in the deposit. No SDRF is provided.

- iProX: IPX0002238000 — https://www.iprox.cn/page/project.html?id=IPX0002238000
- ProteomeXchange: PXD025813 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD025813
- Organism: Homo sapiens (Hep3B / Hep 3B2.1-7). Instrument: Q Exactive.
- Publication: PMID 32891891, J Proteomics 2021;230:103965 — closed access, no PMC full text.

## Why blocked
1. The subproject has **no experiment protocol**, no sample table and no detail objects beyond the
   species; the only search metadata is the informatics protocol (SEQUEST HT, trypsin, oxidation and
   N-acetylation, 20 ppm / 0.02 Da).
2. The run names define six preparation strategies
   (`TOTAL_ACN`, `TOTAL_ERLIC_ACN`, `TOTAL_ERLIC_HCl`, `TOTAL_HCl_50mM`, `Triscine_SDS_ACN`,
   `Triscine_SDS_HCl`) but not whether the trailing numbers are fractions or replicates:
   - `TOTAL_ACN_WB_1..4` and `TOTAL_HCl_50mM_WB_1..4` — four runs with no separation step, so 1-4
     could be replicate injections or four fractions;
   - `TOTAL_ERLIC_ACN_WB_1..30` and `TOTAL_ERLIC_HCl_WB_1..25` — one fractionation series each, but
     no replicate (WB_2/WB_3) series exists to show what a replicate looks like;
   - `Triscine_SDS_*_WB_1..12/16` with `2_*` and `3_*` sub-series plus timestamped re-runs
     (`..._180808181507`, etc.), and stray runs (`WB_SEP_Triscine_SDS_ACN_WB_3`,
     `WB_SEP_Triscine_SDS_HCl_WB_3`) that do not fit the `replicate_fraction` pattern.
3. Because the study compares analytical methods rather than biological conditions, choosing the
   wrong interpretation would mislabel biological versus technical replicates and fractions — the
   deposit gives no evidence to decide it. The paper that could resolve it is closed access.

## What would unblock
- The sample sheet / experimental design table: for each raw file, its preparation method,
  biological replicate, fraction number and technical re-injection status.

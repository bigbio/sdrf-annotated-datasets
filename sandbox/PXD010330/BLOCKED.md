# PXD010330: BLOCKED (sample-to-run mapping of the SWATH runs is not establishable)

Study: THP-1 macrophages, uninfected vs R. conorii vs R. montanensis, 24 h, SWATH-MS plus a DDA (IDA) library, TripleTOF 5600. PRIDE-hosted (not MassIVE). Not previously annotated in datasets/ or sandbox/.

## Reason
27 raw runs exist: 18 SWATH runs of individual samples (CT/Con/Mont _B1_1, _B1_2, _B2_1, _B2_2, plus Con_3, Con_4, Mont_3, Mont_4, THP1_3, THP1_4) and 9 DDA runs of the pooled samples (Pool_{CT,Con,Mont}_1..3 = 3 gel fractions).
- Paper: "Experiments were done in quadruplicate" (4 biological replicates per condition) but each condition has 6 SWATH runs; PCA (Suppl. Fig. 1) shows 6 points per group. Methods also mention "technical replicates" without saying which runs.
- Nothing deposited or published says which run belongs to which biological replicate. The plausible reading (B1 and B2 each injected twice, replicates 3 and 4 once) rests only on file-name suffixes, which the brief says do not establish replicates. "B1/B2" could equally be a batch/block label. Raw-file headers (checked: acquisition dates, vial position, method, gradient) do not resolve it: acquisition order is by condition, a first block of runs dated 2017-03-24..26 and a second block (the *_3/_4 and THP1_3/4 runs) dated 2017-07-23/24 with a changed method timestamp. TIC similarity between runs does not separate replicates.
- Writing one source per run would claim 18 biological samples (false); collapsing by condition would hide the design. Both would invent sample relationships.
- Also: the uninfected runs are named CT_* (B-series) and THP1_3/4 (second block), another naming inconsistency.

## Sources exhausted
PRIDE record and protocols, file list; Europe PMC full text (PMC6414445); Frontiers page; Frontiers supplementary files from figshare (Data Sheets 1-3, Tables S1-S3: SWATH windows, quantified protein lists with condition-level fold changes only, no run names); deposited ProteinPilot library report (FDR xlsx, only the 9 pool runs); the 27 .wiff headers. No GitHub/Zenodo/other repository is linked.

## What would unblock it
A run list or sample sheet from the authors (Curto/Santa/Manadas, CNC Coimbra) stating, for each SWATH run, the biological replicate and which runs are re-injections; or a PRIDE file-description update. With that, annotate as DIA (SWATH) with PRIDE:0000447-style acquisition, 3 conditions, in two SDRFs: PXD010330-swath (6 runs per condition) and PXD010330-library (pools, fractions 1-3, DDA).

## Partial work
partial/samples.pools_DRAFT.tsv: draft source/file mapping for the 9 pooled library runs (this part is established by file names and the paper: pooled 10 ug of each replicate per condition, 3 gel slices). Not built or validated.
Technical settings gathered (for later): TripleTOF 5600 (MS:1000932), nanoLC Ultra 2D, 45 min 2-35% ACN gradient, trypsin, in-gel digestion, acrylamide-alkylated Cys fixed (propionamide, UNIMOD:24 equivalent; PRIDE lists MOD:00417), 60 variable SWATH windows 350-1250 m/z, 1 m/z overlap, library search tolerance 0.05 Da MS / 0.1 Da MS/MS (ProteinPilot 5.0.1), human SwissProt Mar 2017 + malE-GFP, cell line THP-1 (ATCC TIB-202; Cellosaurus CVCL_0006), infections at MOI 10, 24 h, 34 C, malE-GFP internal standard spiked into every sample.

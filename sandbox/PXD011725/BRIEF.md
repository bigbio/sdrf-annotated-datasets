# PXD011725 SDRF annotation report

## Study
Benchmarking accuracy and precision of intensity-based absolute quantification of protein abundances in Saccharomyces cerevisiae (Sanchez, Lahtvee, Campbell et al., Proteomics 2021;21(6):e2000093, doi 10.1002/pmic.202000093; preprint bioRxiv 10.1101/2020.03.23.998237). The PX record lists the publication as "pending"; the paper cites PXD011725 in its data availability statement (checked). Full text was read through WebFetch summaries of the Chalmers PDF and the bioRxiv page (no PMCID retrieved).

## Scope, evidence and decisions
sandbox, 42 rows x 26 cols, template ms-proteomics only.

Deposited: 24 RAW (re-derived from PX PROXI and PRIDE v3 files/all, all entries carry PXD011725) plus h_std_ibaq_quant.rar (MaxQuant/iBAQ output, 960 MB, not opened). All 24 RAW are annotated.
- File names: date prefix 170830 / 170911 / 170929 = the three MS batches (paper: batches 12 and 30 days apart); run numbers 08/10 = R1 (top5/top10), 12/14 = R2, 16/18 = R3 (three biological chemostat replicates), 04 = Int_Std_UPS2_BSA (top5/top10); top5/top10 = Top5 vs Top10 DDA.
- Light/heavy SILAC: paper states every light chemostat sample (CEN.PK113-7D, aerobic glucose-limited, D = 0.1 h-1, triplicate) was mixed 1:1 with a heavy 15N13C-lysine-labelled lysine-auxotroph internal standard, which was also mixed with UPS2 (6:1.1). So R files = 2 rows (SILAC light = sample, SILAC heavy = internal standard); Int_Std files = 1 row (SILAC heavy).
- One assay name per file (file name without .raw); (source name, bio rep, tech rep, fraction) unique; technical replicate = injection order 1-6 (batch, then top5, top10) per source.
- LysC (MS:1001309, paper), Q Exactive Plus (MS:1002634, paper Methods; PRIDE field says Q Exactive MS:1001911), DDA, MaxQuant 1.4.0.8 (paper).
- Verified live in OLS: UNIMOD:259 Label:13C(6)15N(2) exists (not used, see below).

Left not available (why):
- modification parameters, mass tolerances, dissociation method, reduction/alkylation reagents: not stated in paper; MaxQuant parameters only in the unopened rar (and GitHub SysBioChalmers/reproduce, not read). Heavy lysine UNIMOD:259 (K) would be expected but was not asserted because the search settings were not seen.
- genotype: not stated beyond strain; the strain/growth condition is in characteristics[growth condition].
- fractionation: none described; fraction identifier = 1.
- medium composition not given in the sources read.

INFERRED (not stated): that Int_Std_UPS2_BSA files contain only the heavy internal standard (+UPS2, BSA by name) and no light sample; that BSA/UPS2 spike-ins apply (UPS2 human proteins are not annotated as a column); source-name grouping of heavy standard per R set; "SILAC heavy" biological replicate 1 for the Int_Std pool.

Conflicts: instrument Q Exactive (PRIDE) vs Q Exactive Plus (paper); file names say "Orbi2". Raw header not read (shell has no network), so instrument is unverified. PX modifications "No PTMs" ignored.

SDRF file: PXD011725.sdrf.tsv. parse_sdrf validate-sdrf (ms-proteomics, OLS ontology check unavailable, structural only) passes; sdrf_review.py [OK].

## Review status
Pending (not reviewed).

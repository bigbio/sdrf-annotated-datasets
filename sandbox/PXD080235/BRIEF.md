# PXD080235 SDRF annotation report

## Study
Engineering mosaic T7 bacteriophages for dual peptide display (Marchetti et al., Biotechnol J 2026;21(11):e70322, PMID 42952180, PMC13717207, DOI 10.1002/biot.70322). The paper's Data Availability statement cites PXD080235. Lab of T. Teesalu, Univ. of Tartu.

## Scope, evidence and decisions
sandbox, 4 rows (4 RAW x label-free). Deposited vs annotated: PRIDE v3 `files/all` lists 18 files, 4 RAW (all annotated), plus MaxQuant outputs (evidence, peptides, proteinGroups, msms, mqpar.xml, parameters.txt, summary.txt, mzTab), 2 xlsx and tables.pdf. The FTP and file viewer were unreachable (connection timeout), so mqpar.xml/parameters.txt/evidence.txt and raw headers were NOT read.

Sample: PPC1 human prostate carcinoma cells (paper Methods 5.x, DMEM + 10% FBS), lysed in RIPA; Strep-Tactin XT beads loaded with Tstrep mosaic phage, incubated with lysate, biotin-eluted; eluates analysed by LC-MS/MS (Methods 5.10, 5.11). Q Exactive HF, 60 min gradient, HCD NCE 26, MaxQuant 2.2.0.0, Cys carbamidomethyl fixed, Met oxidation + protein N-term acetyl variable (PRIDE data processing protocol and paper agree). Reduction DTT, alkylation chloroacetamide, Lys-C pre-digest then trypsin (only Trypsin is recorded in the single cleavage column). Cell line PPC-1 = CVCL_4778 (Cellosaurus API: male, 62Y, prostate carcinoma, derived from a bone metastasis site, UBERON:0002481 bone tissue; MONDO:0005159 prostate carcinoma and UBERON:0002481 verified in OLS).

Templates: ms-proteomics, human, cell-lines (v1.1.0). Validated per template with parse_sdrf (structural only, OLS deps absent); sdrf_review.py prints [OK].

## Values not available / not applicable
cell type, passage number, sample storage temperature: not stated. Precursor/fragment tolerances: not stated in text (MaxQuant "default"), mqpar.xml unread, so not available.

## INFERRED vs STATED (open points)
- File-name codes are not defined anywhere I could read. R1/R2 and G1/G2 are INFERRED as RPAR/Tstrep (R) and cG7c/Tstrep (G, the non-targeting control) pull-downs, from the paper's Fig 4e volcano plot (RPAR/Tstrep vs cG7c/Tstrep). The WT/Tstrep control is not obviously represented.
- The numeral and the suffix are perfectly confounded: G1_sol, R1_sol, G2_gel, R2_gel. "sol" and "gel" probably mean in-solution vs in-gel digestion, but the paper describes only an in-solution (TCA precipitation) workflow and no in-gel method. I recorded the numeral as biological replicate (INFERRED); it could instead be the digestion method with a single biological sample per bait.
- Organism part = bone tissue follows Cellosaurus site of origin; the paper only says "prostate carcinoma" and PX lists "permanent cell line cell".
- Instrument is from the paper text and PX record; raw headers unread. mods come from the PRIDE processing protocol, not mqpar.xml.
- Factor value[treatment] encodes the bait phage (R vs G), derived from the above inference.

## Unblocking
Confirm the R/G/sol/gel naming with the submitter, or read mqpar.xml (Experiment names, tolerances) and evidence.txt from the FTP folder.

## Review status
pending

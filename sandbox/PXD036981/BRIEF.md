# PXD036981 SDRF annotation report

## Study
The Influence of Symbiosis on the Proteome of the Exaiptasia Endosymbiont Breviolum minutum. Mashini AG et al., Microorganisms 2023, 11(2):292, DOI 10.3390/microorganisms11020292, PMID 36838257, PMC9967746 (CC BY). Europe PMC lists PXD036981 in the paper's data availability statement, so the link is verified. Victoria University of Wellington, NZ.

## Scope, evidence and decisions
annotated 30 rows (30 RAW x 1 label-free channel, 1 fraction, 1 technical replicate). Template: ms-proteomics v1.1.0 only (a dinoflagellate is neither vertebrate, invertebrate nor plant, so no organism template applies).

Deposited vs annotated: the FTP folder holds 30 .raw files, 1 FASTA, MaxQuant mqpar.xml, parameters.txt, summary.txt, peptides.txt, proteinGroups.txt, mzTab.mzTab.gz and Treatment_Assignments.csv. All 30 raw files are mapped (the PX record file list and FTP listing agree; also the 30 filePaths in mqpar.xml). Nothing excluded.

Run to sample to condition map: STATED in the submitter's deposited Treatment_Assignments.csv (Raw file, Sample Identifier, Symbiotic State, Nutrient State). Groups: free-living/high n=9, free-living/low n=8, symbiosis/high n=7, symbiosis/low n=6 (30 of the 36 planned samples; the paper does not explain the shortfall).
- High nutrient = f/2 medium (free-living) or well-fed host (symbiosis); low = artificial seawater or starved host. Stated in the paper's Table 2 caption (read via summary), not in the Methods text.
- Treatment text (21 days, Artemia nauplii five times per week for fed, no food for starved) is from the paper Methods.
- Source name is built from the sample identifier; each run is its own sample.

Instrument Orbitrap Fusion Lumos (paper Methods and PX record agree; not checked in a raw header because raw files are 1.3-1.7 GB and no range read was possible). DDA, HCD 30% NCE, MS1 120k, 375-1599 m/z, 80 min gradient, 200 ng load (paper).

Modifications are taken from the deposited mqpar.xml (precedence over paper): fixed Carbamidomethyl (C); variable Oxidation (M) and Acetyl (Protein N-term, written PP=Protein N-term). Enzyme Trypsin/P, 2 missed cleavages, MaxQuant 1.6.17.0, match between runs on, FDR 0.01.

## Values left not available / not applicable
- precursor mass tolerance: not available (not in the paper and not in the deposited parameters.txt; only the MS/MS tolerances appear there).
- alkylation reagent: not available (search declares fixed Carbamidomethyl but no source names the reagent).
- organism part, cell type, disease: not applicable (unicellular alga, no disease studied). cell type could arguably be filled with "symbiont cell"; kept not applicable.
- fragment mass tolerance 0.5 Da: from parameters.txt MS/MS tol (ITMS); the paper says fragments were read in the linear ion trap (INFERRED link between the two).

## Stated vs INFERRED, conflicts
- INFERRED: characteristics[biological replicate] is an ordinal number within each group (1..n) in file-name order; the deposit gives no replicate numbering.
- INFERRED: label-free quantification (paper does not use the word LFQ; it describes match between runs and log2 precursor intensity). Label = label free sample.
- CONFLICT: paper Methods list variable N-terminal carbamylation + oxidation; the deposited mqpar.xml has Acetyl (Protein N-term) + oxidation. The deposited search was used.
- CONFLICT: paper says reduction was by 1% beta-mercaptoethanol during extraction; no DTT/IAA stated. Reduction reagent annotated as Beta-mercaptoethanol (PRIDE:0000610, the term used in other campaign files); that step is protein extraction rather than a classic reduction before alkylation.
- Replicate counts in the paper (n=9 per treatment; Fig 1 n=13/10) do not match the 30 deposited runs (9/8/7/6).
- Enzyme: mqpar says Trypsin/P, annotated as Trypsin (MS:1001251).
- File name ASW2_200ng_ITHCDt20_90-70v4 lacks the Amir_ prefix; it is annotated as ASW free-living low per the csv. Fed11 and NF8 carry run timestamps; still one run each.

## Validation
parse_sdrf validate-sdrf --template ms-proteomics --use_ols_cache_only: passes, but ontology validation was skipped (OLS dependencies not installed here), so ontology accessions were NOT machine-checked. NCBITaxon:2499525 (Breviolum minutum) was confirmed live in OLS; other accessions (UNIMOD:4/35/1, MS:1002732, MS:1001251, MS:1000422, PRIDE:0000627, PRIDE:0000610) follow the campaign's earlier files and the PX record and were not re-looked-up. sdrf_review.py prints [OK].

## Review status
pending

## Review round 1 (independent reviewer): FAIL -> status sandbox
- Precursor tolerance corrected to 4.5 ppm (deposited mqpar.xml mainSearchTol); no other change.
- Downgraded annotated -> sandbox: the Treatment_Assignments.csv copy used for 7 runs (71, 74, 76, F24, F25, F12, F14) came via a text-render proxy and is 1109 bytes vs the 1285 bytes PRIDE records, so it is unverified. The other 23 runs are backed by file names.
- Biological replicate numbers are ordinals; free-living/high may include re-injections of one culture (F2_4, F2_4_15-11-20, F24; F2_5, F25).
- 30 runs (not the paper's 36) is correct: PRIDE, mqpar.xml and summary.txt all list 30.
Full review: results/reviews/newzealand-1/PXD036981.round1.md

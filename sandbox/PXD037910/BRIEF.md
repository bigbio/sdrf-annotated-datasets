# PXD037910 SDRF annotation report

## Study
Mouse osteoclast homogenates nLC-ESI-MS/MS - WT vs Slc37a2 KO (UWA, Pavlos lab). Paper: Ng, Ribet et al., "Sugar transporter Slc37a2 regulates bone metabolism in mice via a tubular lysosomal network in osteoclasts", Nat Commun 2023, doi 10.1038/s41467-023-36484-2, PMID 36810735, PMC9945426. Its Data availability statement cites PXD037910 (verified; PX record itself says "publication pending").

## Scope, evidence and decisions
Status: sandbox. 60 rows x 37 columns (60 raw files x label-free, 10 gel slices per sample). Templates ms-proteomics + vertebrates + clinical-metadata (the last only to license characteristics[genotype]). Each template validates against the whole file; sdrf_review.py prints [OK].

Deposited vs annotated: PX JSON and the PRIDE FTP index both show 60 .raw (30 Homogenate_BioRep{1-3}_WT_Fraction{1-10}.raw, 30 H{3,5,6}K{1-10}.raw) plus the search outputs AR_20200428_Biological_Triplicate_Homogenates_Pooled_Normalised.msf (29 GB) and .mgf (12 GB). All 60 raw are annotated; msf/mgf not used as data files. File counts re-derived from the FTP listing.

STATED (paper Methods / PX): mouse BMM-derived osteoclasts (RANKL, day 3 plus SPION pulse-chase); total cell homogenates in biological triplicate; 10 ug per lane, 1-D 10% NuPAGE gel cut into 10 fractions, in-gel trypsin digestion (Shevchenko); nLC (EASY-spray 50 cm, 165 min), Orbitrap Fusion, DDA Top Speed, MS1 120k 375-1500, HCD 35%, ion-trap MS2; PD 2.3, UniProt mouse FASTA, trypsin, 2 missed cleavages, precursor tolerance 4.4 ppm. PX instrument Orbitrap Fusion agrees with Methods. Label-free (homogenate vs SL F2 compared by LFQ).

INFERRED (reason for sandbox):
- Genotype of H3K*, H5K*, H6K* = Slc37a2 knockout. No file states it. Basis: PX description says the deposit holds WT and Slc37a2 KO homogenates, the three BioRep*_WT sets are the WT triplicate used in the deposited PD search, and the other 30 files are the only remaining raw. Biological replicate 1-3 for H3/H5/H6 follows file order (H3,H5,H6 may be animal/culture IDs).
- The WT BioRep files were re-uploaded 2023-05 together with the msf/mgf; the H files date from 2023-01 and have different sizes, so they are not duplicates, but the msf (29 GB, not read) was not checked for the file-to-group map.
- Modifications: the deposited .msf was not read (too large for this environment), so the search modifications come from the PX record (MOD terms: phosphorylated residue, acetylated residue, iodoacetamide derivatized residue) and are unverified: Carbamidomethyl C fixed, Acetyl protein N-term variable, Phospho STY variable. Oxidation (M) is not listed in PX and was not added. Residue/terminus targets are assumed.
- Alkylation reagent iodoacetamide taken from PX modification term; the Methods are silent.

Values left `not available` and why: developmental stage, strain, sex (not stated for the BMM donor mice in the sections read); reduction reagent (unstated); fragment mass tolerance (unstated; ion-trap detection).
cell type osteoclast / organism part bone marrow (BMM-derived culture) are from the Methods; disease = normal for both genotypes because the cells are cultured primary cells and no disease is modelled (KO mice have a high-bone-mass phenotype; reviewer may prefer a phenotype column).

Conflicts: PX says "publication pending"; paper found via PMC data-availability text. Sister deposits PXD037006 and PXD037813 (SL enrichment) are separate and not annotated here. Not annotated: SL fractions (not in this deposit).

SDRF file: PXD037910.sdrf.tsv, written with a script and validated with parse_sdrf (each template, --use_ols_cache_only; OLS ontology checking not installed so structural only). OLS accessions verified live: CL:0000092 osteoclast, UBERON:0002371 bone marrow, PRIDE:0000568 SDS PAGE; others (MS:1002416, MS:1001251, MS:1000422, PRIDE:0000627, PRIDE:0000599, UNIMOD:1/4/21) reused from prior campaign files, not re-queried today.

## Review status
pending

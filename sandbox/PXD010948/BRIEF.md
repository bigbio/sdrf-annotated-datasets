# PXD010948 SDRF annotation report

## Study
"To invesigate the role of autophagy in Arabidopsis shoot cellular protein turnover and proteomstasis (15N Spike-in shoot)" (PRIDE, submitter Lei Li, lab head Harvey Millar, UWA/Nankai). Paper: Li L et al., Plant Cell 2022, 34(10):3936-3960, doi 10.1093/plcell/koac185, PMID 35766863, PMC9516138. The paper's accession section names "PXD010992 and PXD010948" as the protein-abundance entries (read via PMC page text), so the PX-linked paper is correct. Siblings PXD010992 (root spike-in, same design), PXD010900 and PXD010932 (turnover) are annotated separately; this file mirrors PXD010992 with tissue changed to shoot.

## Scope, evidence and decisions
Status: sandbox. 324 rows x 33 columns = 162 mzML files x 2 label channels (14N sample = "15N light", PRIDE:0000885; 15N reference = "15N heavy", PRIDE:0000884; one assay name per file). Templates declared on every row: ms-proteomics, plants, clinical-metadata (only to license characteristics[genotype]), all v1.1.0. parse_sdrf run once per template and without template (OLS cache only; ontology validation unavailable in this environment, structural only): clean. sdrf_review.py: [OK], advisory peak_list_data_file (324).

Deposited vs annotated: PRIDE FTP 2022/10/PXD010948 holds only mzML + Mascot .dat (no vendor .d RAW). 3 genotypes x 3 conditions x 3 replicates = 27 sample stems x 6 files (F1-F6) = 162 mzML (+162 .dat). The FTP index and PROXI dataset file list were read; F1-F3 listed file by file (27 pairs each), F4-F6 checked by index size (78k vs 44k chars for ~3.3 fractions) and the PROXI list, not counted one by one. All 162 mzML annotated; .dat are search outputs and not rows. comment[data file] is the mzML because no raw exists.

Design from file names F{n}_{T0|NPT3}_{WT|atg5|atg11}R{r} and F{n}_{WT|atg5|atg11}_T3R{r}.

STATED (Methods): Col-0, atg5, atg11; hydroponic modified Hoagland, 16/8 h, 22 C; 21 d to leaf production stage 1.10 (T0); control in phosphate Hoagland 3 d (T3); Pi starvation in phosphate-free Hoagland 3 d; two plants pooled per replicate, 3 replicates; each 14N sample (50 ug) mixed with 50 ug fully 15N-labelled Col-0 reference (grown 26 d; paper: Wt shoot or root reference), in-solution trypsin, reduction/alkylation (tributylphosphine / iodoacetamide), high-pH HPLC, Agilent 6550 Q-TOF, .d converted to mzML with MSConvert, Mascot 2.3 (100 ppm / 0.5 Da), variable Oxidation (M) and Carbamidomethyl (C).

INFERRED (reason for sandbox status):
- File-name grammar not defined in the paper: R1-R3 = biological replicates; T0 = baseline; "_T3" = +Pi control at 3 d; "NPT3" = Pi limitation at 3 d (read as "no Pi, T3"; token not used in paper). T3 and NPT3 could be swapped if the token means something else.
- Tissue = shoot from the PX title; the paper analyses root and shoot and the sample files themselves do not say tissue.
- F1-F6 = fraction identifier 1-6; paper says 12 pooled fractions, 6 deposited (unresolved).
- Developmental stage PO:0007103 only on T0 rows; T3/NPT3 not stated (not available).
- DDA: Mascot MS/MS search of Q-TOF data, acquisition mode not stated.
- Reference rows use per-mix source names (Col-0_shoot_15N_reference_<genotype>_<cond>_rep<n>) to keep (source, replicate, fraction) unique although the same reference batch is physically reused.

## Conflicts
- Instrument: PX field LTQ Orbitrap (MS:1000449) vs paper Agilent 6550 Q-TOF. Used MS:1002783 (6550 iFunnel Q-TOF LC/MS, verified in OLS); the paper does not say iFunnel; mzML headers (0.4-0.7 GB each) not read.
- Modifications: Mascot sentence gives variable Carbamidomethyl (C) and variable Oxidation (M); MaxQuant sentence (LFQ) gives fixed carbamidomethyl. Followed Mascot (deposited .dat); .dat headers not opened. Siblings differ on Fixed/Variable.
- Methods mention both 1 and 2 missed cleavages; no column carries it.
- Paper describes the abundance experiment as a single T0 harvest, but files include T3 and NPT3 arms.

## Values left not available / not applicable
- disease: not applicable (healthy plants).
- Reference rows: treatment not applicable, developmental stage not available.
- strain or breed for atg5/atg11 rows: not available (Col-0 background not stated in what was read); genotype column carries the mutant.
- No dissociation method, collision energy or scan range columns (not stated for the Q-TOF).
- Reduction reagent tributylphosphine is free text (no accepted ontology term).
- 15N is not a search modification (quantified by the authors' script).

## Ontology checks (OLS live)
PO:0009006 shoot system, MS:1002783, PO:0007103 verified live in this run. PRIDE:0000884/0000885, UNIMOD:4/35, MS:1001251, PRIDE:0000627/0000564/0000599 reused from validated sibling files, not re-queried.

## Review status
pending

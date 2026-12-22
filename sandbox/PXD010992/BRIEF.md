# PXD010992 SDRF annotation report

## Study
"To invesigate the role of autophagy in Arabidopsis root cellular protein turnover and proteostasis (15N Spike-in root)" (PRIDE, submitter Lei Li, lab head Harvey Millar, UWA/Nankai). Paper: Li L et al., Plant Cell 2022, 34(10):3936-3960, doi 10.1093/plcell/koac185, PMID 35766863, PMC9516138. Its Accession numbers section names PXD010992 (with PXD010948) as the protein-abundance entries (root and shoot of Wt, atg5, atg11, control and Pi limitation), so the PX-linked paper is correct. Sibling turnover entries PXD010900 (root) and PXD010932 (shoot) are annotated separately.

## Scope, evidence and decisions
Status: sandbox. 324 rows x 33 columns = 162 mzML files x 2 label channels. Templates declared on every row: ms-proteomics, plants, clinical-metadata (clinical-metadata only to license characteristics[genotype]; plants has no genotype column), all v1.1.0. parse_sdrf (once per template and whole file, OLS cache only, ontology validation unavailable) clean; sdrf_review.py [OK] with advisory peak_list_data_file.

Deposited vs annotated: PRIDE (PROXI list, PRIDE v3 files/all, FTP index) holds mzML plus Mascot .dat search outputs, no vendor raw (.d). 27 sample stems x 6 files (F1-F6) = 162 mzML (+162 .dat). All 162 mzML are annotated; .dat are search outputs, not rows. The 27 x 6 grid was derived from the filename grammar and the ~324-entry size of the file list (370k chars); individual files were spot-checked, not all counted one by one. comment[data file] is the mzML because no raw files exist (hence the advisory).

Sample design (file names F{n}_{T0|NPT3}_{WT|atg5|atg11}R{r} and F{n}_{WT|atg5|atg11}_T3R{r}): 3 genotypes x 3 conditions (T0, T3, NPT3) x 3 replicates = 27 root samples. Each file is one unlabelled (14N) root sample mixed 1:1 (50 ug + 50 ug) with a fully 15N-labelled Col-0 root reference (Methods, stated). Written as two channel rows per file: sample = "15N light" (PRIDE:0000885), reference = "15N heavy" (PRIDE:0000884), one assay name per file. Reference rows use a per-mix source name (Col-0_root_15N_reference_<genotype>_<cond>_rep<n>) so (source, bio rep, tech rep, fraction) stays unique, although the same reference batch is physically reused.

STATED (Methods): Col-0, atg5, atg11; hydroponic modified Hoagland, 16/8 h, 22 C; 21 d to leaf production stage 1.10 = T0; control kept in Hoagland with phosphate for 3 d (T3); Pi starvation = phosphate-free Hoagland for 3 d; 2 plants pooled per replicate, 3 replicates; 15N reference grown from seed 26 d; tributylphosphine reduction, iodoacetamide, in-solution trypsin; high-pH HPLC 96 fractions pooled to 12; Agilent C18 nano chip, 35 min gradient, Agilent 6550 Q-TOF; Mascot 2.3, 100 ppm / 0.5 Da, variable oxidation (M) and variable carbamidomethyl (C) in the Mascot sentence.

INFERRED (reason for sandbox status):
- File-name grammar is not defined in the paper: WT/atg5/atg11 = genotype; R1-R3 = biological replicates; T0 = baseline; "_T3" with genotype first = +Pi control at 3 d; "NPT3" = Pi-limitation at 3 d (the token NPT is not used in the paper; read as "no Pi, T3" from the paper's two T3 arms and the sibling PXD010900 "noPi" arm). T3 vs NPT3 could be swapped only if the token means something else.
- Tissue = root, from the PX title; the paper analyses root and shoot (sibling PXD010948 presumably shoot).
- F1-F6 = fraction identifier 1-6; the paper says 12 pooled fractions, only 6 per sample are deposited (unresolved).
- Developmental stage PO:0007103 (LP.10 ten leaves visible stage) for T0 only; T3/NPT3 plants are ~24 d, stage not stated, so not available.
- DDA: Mascot MS/MS search of Q-TOF data, acquisition mode not stated.

## Conflicts
- Instrument: PX field says LTQ Orbitrap (MS:1000449); paper says Agilent 6550 Q-TOF. Used MS:1002783 "6550 iFunnel Q-TOF LC/MS" (paper does not say iFunnel; mzML headers not read, files 0.5-0.6 GB).
- Modifications: Mascot sentence gives variable Carbamidomethyl (C) and variable Oxidation (M); MaxQuant sentence (used for LFQ) gives fixed carbamidomethyl. SDRF follows Mascot (deposited .dat) as variable/variable; .dat headers were not opened. PX modifications (monohydroxylated, iodoacetamide-derivatised) agree in kind. Sibling PXD010900 used Fixed for carbamidomethyl, PXD010932 used Variable.
- Methods mention both 1 and 2 missed cleavages; no column carries it.
- Paper says the abundance experiment was a single T0 harvest, but files also contain T3 and NPT3 arms matching the PX description (control and Pi limitation).

## Values left not available / not applicable
- disease: not applicable (healthy plants; mutants are not diseases).
- strain or breed for atg5/atg11: not available (Col-0 background not stated in what was read); genotype column carries the mutant.
- Reference rows: treatment not applicable, developmental stage not available.
- No dissociation method, collision energy, scan range columns (not stated for the Q-TOF).
- Reduction reagent tributylphosphine is free text (no accepted ontology term).
- 15N is not a search modification (quantified by the authors' own script).

## Ontology checks (OLS live)
PRIDE:0000885 15N light, PRIDE:0000884 15N heavy, MS:1002783 6550 iFunnel Q-TOF LC/MS, PO:0007103 LP.10 ten leaves visible stage verified; PO:0009005 root verified (organism part written as label "root"). UNIMOD:4/35, MS:1001251, PRIDE:0000627/0000564/0000599 reused from validated sibling files, not re-queried.

## Review status
pending

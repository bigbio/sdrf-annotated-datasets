# PXD010900 SDRF annotation report

## Study
"To invesigate the role of autophagy in Arabidopsis root cellular protein turnover and proteostasis" (PRIDE, submitter Lei Li, lab head Harvey Millar, UWA/Nankai). Paper: Li L et al., Plant Cell 2022, 34(10):3936-3960, doi 10.1093/plcell/koac185, PMID 35766863, PMC9516138 (open access). The paper's Data Availability names PXD010900 and PXD010932 as the root and shoot protein-turnover datasets for Wt, atg5 and atg11 under control and Pi limitation (citation of the PXD verified). PXD010900 = root (per PX title); PXD010932 (not read) is presumably the shoot set.

## Scope, evidence and decisions
Status: sandbox. 120 rows, 33 columns; templates ms-proteomics + plants (v1.1.0). Validated per template with parse_sdrf (clean) and sdrf_review.py ([OK], advisory: peak_list_data_file).

Deposited vs annotated: the PRIDE FTP folder (2022/07/PXD010900) holds only `F{1-6}_<sample>.mzML` and Mascot `F{1-6}_<sample>.dat`; there are NO vendor raw files. 19 sample stems x 6 files = 114 mzML (+114 .dat). Stems: 14NWTR1; 15N{WT,ATG5,ATG11}R1-3; 15N{WT,ATG5,ATG11}noPiR1-3. Every one of the 114 mzML is annotated (comment[data file] = the mzML, the only deposited spectra files, hence the peak_list advisory). Rows: 108 (15N files, 1 label row) + 6 x 2 (14NWTR1 files, 2 label rows) = 120. The completeness of 114 was derived from the full F1 listing, the PROXI file list and the end of the FTP index; F2-F5 were not counted file by file.

Stated (paper Methods): Arabidopsis Col-0 (Wt), atg5, atg11; hydroponic modified Hoagland, 16/8 h, 22 C; 21 d to stage 1.10, then 3 d 15N labelling then harvest (T3); Pi arm = Pi-free Hoagland for the 3 d; root and shoot harvested separately; 2 plants pooled per replicate, 3 biological replicates; tributylphosphine reduction, iodoacetamide, in-solution trypsin; high-pH HPLC 96 fractions pooled to 12; Agilent C18 chip, 35 min gradient, Agilent 6550 Q-TOF; Mascot 2.3, 100 ppm / 0.5 Da, fixed carbamidomethyl (C), variable oxidation (M).

INFERRED (file-name tokens are not defined in the paper): WT/ATG5/ATG11 = genotype; noPi = Pi starvation arm (else +Pi control); R1-3 = biological replicates; F1-F6 = fraction identifier 1-6 (the paper says 12 pooled fractions, only 6 per sample deposited); `15N...` = progressively 15N-labelled sample (label "15N", PRIDE:0000620); `14NWTR1` = the unlabelled 14N WT sample mixed 1:1 with the fully 15N-labelled WT reference (Methods), written as two label rows (15N light PRIDE:0000885 for the sample, 15N heavy PRIDE:0000884 for the reference, source "Col-0_root_15N_reference"). DDA is inferred (Mascot MS/MS search of Q-TOF data; acquisition mode not stated). Root for all runs from the PX title (the paper deals with root and shoot).

Conflicts: PX instrument field says 6520A Q-TOF; paper says 6550 Q-TOF, used MS:1002783 "6550 iFunnel Q-TOF LC/MS" (the paper does not say iFunnel; PXD010932 raw headers not available, mzML only not checked). Paper contradicts itself on missed cleavages (1 vs 2); no column carries it. PX modifications (monohydroxylated, iodoacetamide-derivatised) agree with the Mascot mods.

## Values left not available / not applicable
- characteristics[developmental stage] not available: paper gives Boyes-style "leaf production stage 1.10" (kept in growth condition text), no clean EFO term looked up.
- characteristics[disease] not applicable (healthy plants, mutants are not diseases).
- treatment / sampling time not available for the 14N rows (Pi condition and timing of the 14N spike-in sample not stated).
- dissociation method not available (not stated; Q-TOF, not guessed).
- Mascot search sets no 15N modification; none declared. Deposited .dat were not opened (shell offline, not downloaded); mods from the paper, not from the .dat headers.
- Genotype is not licensed by plants/ms-proteomics, so it is carried in characteristics[strain or breed] (and the factor); the Col-0 background of atg5/atg11 is not stated in what was read.
- Reduction reagent tributylphosphine written as free text (no accepted ontology term found; MeSH only).

## Judgement calls to attack
1. 14NWTR1 two-channel treatment; 2. fraction 1-6 vs 12 pooled; 3. noPi meaning; 4. mzML as comment[data file]; 5. 15N label term for partial labelling; 6. instrument 6550 vs PX 6520A.

## Review status
pending

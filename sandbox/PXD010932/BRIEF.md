# PXD010932 SDRF annotation report

## Study
Protein turnover (15N progressive labelling, 3 d) in Arabidopsis thaliana Col-0, atg5 and atg11 mutants under control and phosphate (Pi) limitation; PX title "To invesigate the role of autophagy in Arabidopsis shoot cellular protein turnover and proteostasis, part 2". Paper: Li et al. 2022 Plant Cell 34(10):3936-3960, doi 10.1093/plcell/koac185, PMID 35766863, PMC9516138. The paper's Data availability section names PXD010932 (with PXD010900) as the protein-turnover entries, so the PX-linked paper is correct.

## Scope, evidence and decisions
sandbox: 114 rows x 33 columns (114 mzML files, 1 row per file; label-free-style single-channel rows, no multiplexing). Templates declared on every row: ms-proteomics, plants, clinical-metadata (clinical-metadata only to license characteristics[genotype]; plants has no genotype column). Validated with parse_sdrf once per template and with the all-rows sdrf_review.py gate: no errors ([OK], advisory peak_list_data_file).

Deposited vs annotated: PRIDE FTP 2022/07/PXD010932 holds 228 files = 114 mzML + 114 Mascot .dat search outputs, no vendor RAW (Agilent .d) files. All 114 mzML are annotated (19 conditions x 6 files F1-F6); the .dat files are search outputs and are not rows. comment[data file] is the mzML because no raw files exist (CI advisory peak_list_data_file is expected).

Stated (Methods): species/Col-0, atg5/atg11 lines, hydroponic modified Hoagland growth (16/8 h, 22 C), 21 d natural-abundance to stage 1.10 (T0), then 3 d in 15N medium (progressive labelling), three biological replicates (two plants pooled), Pi starvation = Hoagland without phosphate for 3 d, reduction tributylphosphine and alkylation iodoacetamide (Sigma kit), trypsin, high-pH HPLC fractionation, Agilent 6550 Q-TOF, Mascot 2.3 searches 100 ppm / 0.5 Da, variable Oxidation (M) and Carbamidomethyl (C).

INFERRED (reason for sandbox status):
- Filename grammar -> design: genotype WT/ATG5/ATG11; suffix R2/R3 = biological replicates 2/3 (unsuffixed, or R1 for ATG11, = replicate 1); "noPi" = Pi limitation, absent = control. No sample table is deposited; this is read from file names plus the abstract/Methods.
- "F1".."F6" = fraction identifier 1-6. The paper says each sample was split into 96 high-pH fractions pooled to 12 fractions; only 6 per condition are deposited. Possible conflict not resolved.
- Tissue = shoot (PX title/description "shoot"; paper pair PXD010900 = presumably root). The Methods say leaf and root tissues were extracted, so the tissue assignment of this entry rests on the PX record.
- WT14N (one file set, WT only) = natural-abundance 14N unlabelled WT sample; encoded label "label free sample", treatment "control, no 15N label". Its role (could also be a 14N sample plus 15N reference as in the abundance entries) is unverified.
- Developmental stage LP.10 ten leaves visible stage (PO:0007103) from "stage 1.10 (T0)"; plants were harvested 3 d later.

## Conflicts
- Instrument: PX says LTQ Orbitrap (MS:1000449); paper says Agilent 6550 Q-TOF with .d converted to mzML. Used MS:1002783 (6550 iFunnel Q-TOF LC/MS). The mzML headers and .dat were not read (files 0.6-1 GB / 50-200 MB).
- Modifications: Methods give two search descriptions: Mascot (variable Oxidation M + variable Carbamidomethyl C, deposited .dat) and MaxQuant LFQ (fixed carbamidomethyl, variable oxidation and N-term acetyl, used for the label-free comparison). SDRF follows Mascot since .dat is the deposited output; .dat parameters were not read to confirm. PX modifications (monohydroxylated residue, iodoacetamide derivatized residue) agree in kind.
- 15N labelling is not given as a search modification (quantification by in-house LPF script); label encoded as PRIDE "15N" (PRIDE:0000620 verified in OLS), plain text as in earlier files.

## Values left not available / not applicable
- disease: not applicable (healthy plants).
- No dissociation method, collision energy, scan range columns: not stated for the Q-TOF, columns omitted.
- Reduction reagent tributylphosphine is free text (no PRIDE term found in OLS; MeSH tri-n-butylphosphine only).

## Ontology checks (OLS live)
PRIDE:0000620 15N; MS:1002783 6550 iFunnel Q-TOF LC/MS; PO:0009006 shoot system; PO:0007103 LP.10 ten leaves visible stage; UNIMOD:4/35, MS:1001251, PRIDE:0000627/0000564/0000599 reused from validated sibling files. Species and PO label/accession pairs were only checked as labels (parse_sdrf ran without OLS dependencies, structural validation only).

## Review status
pending

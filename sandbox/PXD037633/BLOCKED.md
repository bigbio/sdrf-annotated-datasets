# PXD037633: BLOCKED (sample-to-condition design not establishable)

## Study summary

- PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD037633 ("Lfc phospho-proteome")
- Publication: Coló, Seiwert, Haga. J Cell Sci 2023; 136(9):jcs260740. PMID 37129180, https://doi.org/10.1242/jcs.260740
- Sibling deposit (GEF pulldown, different experiment): https://www.ebi.ac.uk/pride/archive/projects/PXD037596
- Organism: Mus musculus; fibroblasts (CL:0000057), per the PRIDE record.
- Files: 24 Thermo .raw files (Q Exactive HF, label-free DDA) and 3 MaxQuant tables.
  - `20200826_coreQEP2_..._Orbi3625_TP_Sample01-12.raw`: total proteome (method InSolutionTotalProteome.meth)
  - `20200828_coreQEP1_..._Orbi3625_Sample01-12.raw`: Fe(III)-NTA phospho-enriched (method InSolutionTotalProteome_Phospho.meth)

## Exact reason

No accessible source says what Sample01 to Sample12 are: cell line or genotype, substrate or
treatment (for example fibronectin or suspension), replicate structure, or the number of
independent biological samples. A sample number or vial position does not establish biological
replicates, and the design would have to be invented. No SDRF was written.

## What was tried

| Source | Result |
|---|---|
| PRIDE record | Protocol describes serum starvation, suspension and lysis, but no groups, replicate count or run list. The text does not say whether cells were replated on a substrate. |
| PRIDE file list and FTP directory | 24 raw files and 3 MaxQuant tables; no design, sample sheet, mqpar.xml or summary.txt. |
| Deposited MaxQuant tables (all 3) | Experiment names are only `01` to `12`. |
| Raw-file headers (first 256 KiB of all 24) | Plate positions (E.., C01-C12), method and file paths only; no sample names or conditions in the strings read. |
| Europe PMC | Abstract only; not in PMC; no open full text or supplementary files. |
| Publisher (journals.biologists.com, via DOI) | HTTP 403. OpenAlex and Unpaywall flag the article as bronze open access at this same publisher only, with no repository copy. The refusal was not worked around. |
| Preprint search, figshare, Zenodo | No preprint or deposit found. |
| PXD037596 | Different experiment with numbered files; its community SDRF was not used as evidence. |

## Observation from the data (a hypothesis, NOT used for annotation)

LFQ intensities in `Orbi3625_TotalProteome_proteinGroups.txt` (log2, approximate) split into three blocks:

| Samples | Itgav | Itgb1 |
|---|---|---|
| 01-04 | about 32 | 23-25 |
| 05-08 | 27-29 | about 32 |
| 09-12 | 29-31 | 30-32 |

The enrichment protein table shows the same split. This would be compatible with three integrin-reconstituted
fibroblast lines (alphaV only, beta1 only, both) in quadruplicate. That is an inference from
protein intensities: it does not establish line identities, plating condition, or whether the
four members of a block are biological replicates.

## What would unblock it

Any one of the following:

- The article's Methods, figure legends and supplementary tables (a copy supplied by someone with access) stating the phosphoproteome design and replicate number.
- A run or sample sheet from the submitters or core facility mapping Sample01-12 (both the TP and enriched series) to cell line, condition and biological replicate.
- Confirmation that TP Sample N and enriched Sample N come from the same lysate.

## Notes for a later annotation

- PRIDE's structured fields list "SWATH MS", "iTRAQ" and "Peptide counting". These conflict with the protocol (data-dependent, top 12, HCD NCE 28) and with the MaxQuant LFQ output; use label-free DDA.
- Protocol: LysC then trypsin; 2-chloroacetamide (carbamidomethyl, fixed); variable Oxidation (M), Acetyl (protein N-term, assumed), Deamidation (NQ) and Phospho (STY, enriched set); 4.5 ppm precursor, 20 ppm fragment.
- Gradient in the raw header of TP Sample01 matches the protocol (2 to 30 % B over 120 min at 250 nL/min).

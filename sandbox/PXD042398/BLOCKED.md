# PXD042398: BLOCKED (no SDRF built)

Reason: spec-limitation. In every run set, three sample series share the same reporter channels (unlabelled, Ala-tagged and Gly-tagged TMTpro and/or IBT16), told apart only by the precursor mass tag. SDRF has one `comment[label]` value per row and no agreed term or column for the (mass tag, reporter) pair. The nominal per-channel mixing amounts are also not stated in any source that could be read.

Unblock: (1) an agreed SDRF encoding for tag-plus-isobaric hyperplexing (A-/G-TMTpro and A-/G-IBT16 channels; IBT16 channels also lack ontology terms), and (2) the per-channel E. coli / HeLa mixing table from the article main text or the submitters.

## What was established

- Dataset: https://www.ebi.ac.uk/pride/archive/projects/PXD042398
- Article: Wu Z, Huang X, Huang L, Zhang X. Anal Chem 2024. PMID 38215345, DOI 10.1021/acs.analchem.3c03036.
- Human (HeLa) and Escherichia coli peptide mixtures (abstract).
- 120 raw files in three sets of 40 bRPLC fractions: TAG-TMT (3 x 18 = 54 channels), TAG-IBT (3 x 16 = 48), TAG-IBT-TMT (102).
- Orbitrap Fusion Lumos, SPS-MS3; Lys-C then trypsin; propionamide (C) fixed; oxidation (M) variable; 10 ppm / 0.6 Da; Proteome Discoverer 1.4 with Mascot 2.7 (PRIDE protocols).
- Supplementary Figures S4, S5, S15, S16 and Tables S1, S2: E. coli is quantified in all channels. HeLa quantification is shown for channels 118N-122 and 131N-135N; in Table S1 the human signal in the other channels is several-fold lower. That HeLa was left out of those channels is an inference, not a stated design.
- The measured E. coli medians follow different 1/2/4 patterns in the unlabelled, Ala and Gly series. These are measurements, not stated input amounts, and were not used as sample metadata.

## Sources tried

- PRIDE record and file list: no channel or mixing table. Deposited files other than raw are twelve .msf results of about 15-16 GB each; they were not downloaded.
- Europe PMC (PMID 38215345): abstract only, no open full text; the article is subscription access.
- ACS figshare supplement: si_001.pdf (Figures S1-S18), si_002.xlsx (Table S1), si_003.xlsx (Table S2). Sheet names and the first rows of Table S1 and per-channel medians of its protein sheets were read; no design table was found there. Table S2 was listed but its rows were not read.
- Europe PMC title search: no preprint found.

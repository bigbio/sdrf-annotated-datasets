Reason: no-sample-map (plus no-channel-map, contradicting-evidence on instrument)
Unblock: The submitter provides a table mapping every deposited run file to its sample, plus the TMT channel map and the acquisition instrument per file.

PXD045260 (phage jumbo-nucleus ChmC; E. coli MC1000 + phage Goslar, P. aeruginosa + phage PhiPA3) holds 45 files from several different experiments. The design cannot be established for the whole deposit.

- The raw-category files 1.p to 17.p (17 files, no mapping anywhere in the PRIDE record, paper or Supplementary Tables S1-S6) cannot be assigned to a sample. The headers of 1.p and GoslarTimepoints-1.p say timsTOF (Bruker), while the paper and PRIDE protocol say Orbitrap Fusion Lumos. The mgf files carry ion mobility. The JP_*.wiff files are TripleTOF 5600 (read from the .wiff header). The instrument is contradictory across files and the paper.
- TMTgp176KDset2-6.p is a TMT run (the PRIDE record lists TMT). The paper mentions TMT-tag mass spectrometry, but no channel-to-sample map is published (Methods, Supplement and Tables S1-S6 do not contain it).
- The ChmC knockdown LFQ experiment has 4 non-targeting and 4 knockdown runs (EE_N901..N904, EE_G901..G904 mgf). The group of each file is inferred only from ChmC peptide abundance in the deposited mzid/mgf spectra. Table S5 labels replicates 1-4 but does not say which file is which replicate. Replicate numbers cannot be assigned without invention. Only the 4 mgf files and one mzid (peptides_1_1_0.mzid) exist for them; there is no raw file.
- The Goslar time course (EE_E0_b/E30/E60/E90/E110 mgf + mzid, and GoslarTimepoints-1..5.p) is a single replicate per time point (paper: single replicate). The file-to-time mapping of the .p files is not stated. The mzid for E110 points to the E90 mgf location, which is an inconsistency. The search settings differ between the experiments (PTM searches with Bio-ID, Biotin, GG, Phospho and others, versus carbamidomethyl only).
- The PhiPA3 time course (JP_Untreated/30/60/90 .wiff) is searchable only from proprietary .group files; no search parameters are readable.

The mgf and mzid files are derived peak lists and results, not raw data. A partial SDRF would leave 17+ raw files and the TMT file unannotated, so none was submitted. Draft tables were not kept in out/.

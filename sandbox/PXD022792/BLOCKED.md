# PXD022792 annotation blocked

PXD022792 (plasma proteomics of Kenyan/Malawian children with complicated severe malnutrition, Wen et al., Sci Adv 2022, PMC8849276, doi 10.1126/sciadv.abj6779, PMID 35171682; PX record links this paper) is a TMT 10-plex study on a Q Exactive. Plasma was depleted of the 12 most abundant proteins before labelling. The paper reports proteomics on admission plasma of 87 case-control pairs (87 non-survivors, 87 survivors; 92 + 92 in the whole nested study). 32 RAW files are deposited (`F75_BATCH1` to `F75_BATCH32.raw`, each with a same-named `.mgf`), plus MaxQuant 1.6.5.0 outputs (`mqpar.xml`, `parameters.txt`, `summary.txt`, `peptides.txt`, `proteinGroups.txt`) and a human FASTA.

The channel -> sample map is not available:
- **MaxQuant `mqpar.xml` / `summary.txt`:** experiments are just the numbers 1 to 32 (one per RAW file), with no fractions and no per-channel sample names. Searches used reporter-ion MS2 quantification (multiplicity 1, `Labels0` empty), trypsin/P, carbamidomethyl (C) fixed, oxidation (M) and protein N-term acetyl variable.
- **Paper:** the Methods state only "Tandem Mass Tag 10-plex kit", a Q Exactive Orbitrap, and a Dionex nanoLC with a 75 um x 50 cm C18 column. They give no batch layout, no channel table and no pool/reference channel definition. ComBat batch correction is mentioned without the design.
- **PRIDE record:** the PX file list holds only RAW, mgf, MaxQuant outputs and the FASTA; there is no sample-metadata or study-design file.
- **Arithmetic:** 174 patient samples (87 pairs) over 32 TMT 10-plex runs (320 channels) cannot be reconciled without the design, so pools, repeats and the case/control placement per batch cannot be inferred.

Search parameters are recoverable, but with no channel identities no SDRF is emitted. Run-level sample identity (survivor vs non-survivor, age, sex) cannot be assigned to any (file x channel) row.

**Evidence checked:** PX record JSON (ProteomeCentral PROXI); PRIDE FTP `summary.txt` and `mqpar.xml` (experiments and file paths section; modification and label sections not read in full); Europe PMC record (PMC8849276, CC BY); PMC full text (Results and Methods sections on proteomics, data preprocessing). Not checked: article supplementary files and Science Advances supplementary tables; reference 45 (earlier method paper).

**To unblock:** the TMT channel layout for each of the 32 batches (from the authors, J. Njunge, KEMRI-Wellcome, or a supplementary sample-to-batch/channel table), including which channels are pooled references.

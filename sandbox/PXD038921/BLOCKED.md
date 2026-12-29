# PXD038921 - BLOCKED (TMT channel map cannot be established)

Reason: No accessible source says which TMT channel carries which sample in either of the two TMT sets, or which set holds which treatment time.
Unblock: The submitter (or the Yareta deposit of the paper, once reachable and if it holds it) supplies the channel-to-sample table (treatment, time point, replicate) for both TMT sets.

## Established
- PRIDE PXD038921 (DOI 10.6019/PXD038921), "Subcellular location defines GPCR signal transduction". Paper: Sci Adv 2023, DOI 10.1126/sciadv.adf6059, PMID 37075112, PMC10115417.
- Homo sapiens HEK293 cells stably expressing FLAG-DOR. 100 nM SNC80 with or without 100 uM ICI 174,864, for 5 or 25 min, against mock or ICI-only controls, N = 3. The PRIDE text omits the ICI concentration.
- TMT labelling: the paper says TMT10plex, PRIDE says "TMT-9plex". The number of channels used per set is not stated.
- 16 raw files. Set "20200121 pl20004": one phosphopeptide run (..._P) and 13 high-pH fractions (..._HpH_F00 to F12). Set "20220413 pl22013": one phosphopeptide run (..._P) and one non-phosphopeptide run (..._NP).
- Orbitrap Fusion Lumos, DDA, trypsin, Mascot 2.5.1 in Proteome Discoverer. 10 ppm / 0.02 Da. Fixed: carbamidomethyl (C), TMT on K and peptide N-term. Variable: oxidation (M), phospho (S,T,Y).

## Why blocked
- Full text, supplementary PDF (figures, table legends) and supplementary Tables S1 and S2 contain no channel assignment. Table S2 gives only peptide-level ratios per condition.
- PRIDE holds no sample sheet or experimental design file among its raw, peak and mzIdentML files. The raw header read from the 2020 phosphopeptide run names the plate and method, not the samples. The mzIdentML read in part (2020 phosphopeptide run) showed no sample names.
- The paper points to the Yareta deposit 10.26037/yareta:g4kupsxgebdn7mowwd6dpfrvuq for other data. Its landing page returned HTTP 503 on repeated attempts and its access host failed TLS name verification, so its contents were not inspected.
- Which set is 5 min and which is 25 min, or whether the split is by something else, is not stated. Acquisition date and file names do not establish it.

## Not produced
No SDRF or provenance record.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD038921
- https://europepmc.org/article/PMC/PMC10115417
- https://doi.org/10.26037/yareta:g4kupsxgebdn7mowwd6dpfrvuq

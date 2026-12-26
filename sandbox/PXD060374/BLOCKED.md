# PXD060374: BLOCKED (no TMTpro channel-to-sample map)

Haematococcus lacustris (pluvialis), wild type NIES-144 and mutant JWHIB 27-38, high-light stress at 0, 48 and 72 h,
TMTpro 18-plex proteome and phosphoproteome, MaxQuant, Orbitrap Eclipse.
24 raw files: Red_total_1..12 (unenriched) and Red_Phospho_1..12 (FeNTA-enriched).

## Reason

No source read states which TMTpro 18-plex channel carries which strain, time point and replicate.
The design is stated (triplicate samples of wild type and mutant at 0, 48 and 72 h, labelled separately and mixed),
and 2 strains x 3 times x 3 replicates matches 18 channels. That match does not give the channel order.
An SDRF would need one row per channel and file (18 x 24 = 432 rows), each naming a sample, so assigning them
would invent the sample-to-channel map. No partial SDRF was written.

## Sources checked

| Source | Result |
|---|---|
| PRIDE record and file list (https://www.ebi.ac.uk/pride/archive/projects/PXD060374) | 18-plex and design stated; no channel map; no design or sample sheet among the files |
| ProteomicsSearch.zip, PhosphoproteomicsSearch.zip (file listings) | Andromeda peptide and sequence index files; no mqpar.xml, summary or experimental design |
| ProteomicsAndromeda.zip, PhosphoproteomicsAndromeda.zip (file listings) | Peak lists and Andromeda parameter/result files; no design file |
| Both mzTab files (metadata section) | Identification type; 12 ms_run entries each; no assay, study variable or sample entries |
| Paper, doi:10.1016/j.algal.2026.104546 | Article text not retrieved (closed access, not in Europe PMC) |
| Paper supplementary files mmc1 to mmc7 (publisher file server) | Figure legends and supplementary text for Figures S1 to S7; no channel table seen in the text |
| Public doctoral thesis covering this experiment (http://hdl.handle.net/1903/34022), Chapter 4 methods | Same design and TMTpro 18-plex wording; no channel table found |
| Earlier related paper (PMID 39129585) / thesis Chapter 3 | Different experiment with a different TMT plex; its layout does not apply |
| Start of Red_total_1.raw (first 1.6 MB, instrument method strings) | Method names; no sample or channel names seen |

No code or data repository link was found in the PRIDE record; the paper's data availability statement was not read.

## What would unblock it

A table from the submitters (or the article's Methods, if it holds one) giving, for each of the 18 channels
(126 to 135N), the strain, time point and biological replicate, and confirming that the same layout was used for
the total and phospho fractions (one labelled mixture, as the protocol describes).

## Notes for a later annotation

- Templates: ms-proteomics. TMTpro 18-plex; 12 basic-pH fractions for each of the two analyses.
- Total and phospho-enriched analyses of the same samples should be separate SDRF files.
- Trypsin; carbamidomethyl (C) fixed; TMTpro (K, peptide N-term) fixed; oxidation (M) and protein N-term acetyl
  variable; phospho (S, T, Y) variable for the enriched set. Tolerances 4.5 ppm precursor (main search), 20 ppm fragment.
- DDA, HCD 34%, MS2 in the Orbitrap, per the PRIDE protocol.
- The PRIDE sample protocol also describes a second mutant (KREMS 23D-3); the mass-spectrometry design it states
  is wild type and mutant only. Confirm with the submitters that the second mutant is not in the mixture.

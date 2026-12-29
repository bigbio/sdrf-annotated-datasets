# PXD009978 - blocked

Reason: no-channel-map. No source that could be retrieved states which TMT channel holds which gradient fraction or sample, or how the deposited run series relate to biological replicates.

Unblock: A curator (or the submitter) provides the TMT channel table of the LOPIT experiments: channel to density-gradient fraction for each series (Blue, Green, Black), the TMT reagent plex, and whether each series is an independent biological replicate. The methods of the article (DOI 10.1105/tpc.19.00081), or its accepted manuscript (DOI 10.17863/cam.40713), are the first place to look. Automated retrieval of both was refused; neither has been read.

## Established

- Arabidopsis thaliana (NCBITaxon 3702), cell suspension culture; TMT quantification; Orbitrap Fusion Lumos (PRIDE record).
- 60 raw files in three series of 20: Lopit_CO3_Blue_F16-F35, LOPIT_CO3_Green_15-34, Lopit_CO3_Black_30-49. The number suffixes look like fraction numbers; the meaning of the colour names is not stated in any source read.
- Search settings in the deposited LOPIT_CO3_Green_F25.mzid.gz (Mascot 2.6.0): trypsin, 2 missed cleavages; precursor 20 ppm, fragment 0.6 Da; fixed Carbamidomethyl (C), TMT6plex (K, N-term); variable Oxidation (M), TMT6plex (S, T).
- The PRIDE data-processing text differs: Mascot 2.3.02, 10 ppm precursor, and it also lists deamidation (NQ), which is not among the search modifications of that mzid file. Re-check this when annotating.
- The deposit holds only raw, mgf, mzid and mzTab files; no design, parameter or sample table.
- Not a duplicate of PXD004596 (the free-flow electrophoresis data of the same study, label free).

## Sources tried

- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD009978
- Europe PMC (PMID 31266899): abstract only, no open full text, no supplementary files.
- Publisher PDF (plantcell.org): HTTP 403. PMC6751122: browser verification page. University of Cambridge repository (handle 1810/293579): HTTP 429 on three attempts. University of Melbourne repository (handle 11343/297437): browser check page. NVA record (handle 11250/4611710): no file obtained.
- Supplement on Dryad (doi:10.5061/dryad.89s4n70), download refused (HTTP 403); the public Zenodo copy (record 4932539) was read for Table S1 (organelle proteome lists) and Table S3 (sub-Golgi protein lists, "mean of 4 LOPIT replicates"). Neither gives a channel map. Table S2 (antibodies, per the Dryad file description) returned HTTP 504; the image archives (S4) were not downloaded.
- Web search for a preprint or other description of the labelling design: none found.

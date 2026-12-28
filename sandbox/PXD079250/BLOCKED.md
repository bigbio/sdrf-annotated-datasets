# PXD079250: Multi-Omics Elucidation of Cyclic Lipopeptide Pseudodesmin A-Mediated Biofilm eradication in Vancomycin-Resistant Enterococcus faecalis

Reason: Wrong data deposited. PXD079250 (IPX0017611000) is described as a Pseudodesmin A multi-omics study of vancomycin-resistant Enterococcus faecalis R508 on an Orbitrap Astral, but its 10 raw and search-result files are the data of PXD068514 (IPX0013495000): a TMT6plex study of anthraquinone-2-carboxylic acid (ACA) against methicillin-resistant Staphylococcus aureus by the same laboratory. The deposit holds no acquisition from the study it describes. An SDRF under PXD079250 would either describe samples for which no data exist or duplicate another accession's samples under the wrong study.

Unblock: The submitter or iProX replaces the files of IPX0017611000 with the E. faecalis / Pseudodesmin A acquisitions, with a sample map. If instead the deposit is meant to hold the MRSA data, the record needs correcting or withdrawing in favour of PXD068514.

## Checked

- `https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD079250`
- `https://www.iprox.cn/proxi/datasets/PXD079250`
- `http://download.iprox.org/IPX0017611000/IPX0017611001/` — http://download.iprox.org/IPX0017611000/IPX0017611001/ (raw headers, pep.xml header, Proteins and PeptideGroups tables)
- `https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD068514`
- `http://download.iprox.org/IPX0013495000/IPX0013495001/`
- `https://doi.org/10.1016/j.mcpro.2026.101709` — https://doi.org/10.1016/j.mcpro.2026.101709 (metadata and abstract; full text not retrieved, publisher returned HTTP 403)
- `https://ars.els-cdn.com/content/image/1-s2.0-S1535947626002057-mmc1.xlsx` — https://ars.els-cdn.com/content/image/1-s2.0-S1535947626002057-mmc1.xlsx (and mmc2 to mmc4)
- Literature search for PXD079250, IPX0017611000 and Pseudodesmin A with E. faecalis: no publication of the described study found

## Notes for a later annotation

- All 10 raw files and 5 search-result files have the same names and byte sizes in PXD079250 and PXD068514. For each raw file, the first 64 KiB and 64 KiB at offset 700000000 are identical (20 of 20 ranges). BP20220888_Proteins.txt has the same SHA-256 (79743237...ad6530a). Whole raw files were not hashed.
- Raw headers of all 10 files: internal names 888_F1..888_F10, folder baipu_20221226, method baipu_TMT6plex_4ul_Easy1200_65min_direct_injection_HCD.meth, Orbitrap Fusion Lumos. The record says Orbitrap Astral.
- Proteome Discoverer 2.4 search (2022-12-28): S. aureus UniProt FASTA, TMT6plex reporter quantification, project title names MRSA bacterial cells. All 1562 reported proteins are S. aureus.
- PXD068514's title matches the Molecular & Cellular Proteomics paper (DOI 10.1016/j.mcpro.2026.101709); that paper's supplementary protein abundances reproduce the deposited values.
- **Reusable metadata for PXD068514**: `{"note": "Recovered while investigating; it applies to PXD068514, not to the study PXD079250 describes.", "label": "TMT6plex", "channel_map": {"TMT126": "CG1", "TMT127": "CG2", "TMT128": "CG3", "TMT129": "EG1", "TMT130": "EG2", "TMT131": "EG3"}, "channel_map_evidence": "mmc4.xlsx sheet '1. Target proteins': Abundance CG1..EG3 equal the deposited F1: 126..131 abundances times one constant factor per channel (16 of 16 proteins, coefficient of variation about 1e-15). Reading CG as untreated control and EG as ACA-treated is inferred from the labels (the search also marks 126 as Control); the paper's full text was not read.", "fractions": "F1.raw..F10.raw, one TMT6plex set", "instrument_from_raw_header": "Orbitrap Fusion Lumos (the PXD068514 record says Q Exactive HF-X)", "search_settings": "Trypsin, 2 missed cleavages; 10 ppm precursor, 0.02 Da fragment (Sequest HT node); fixed Carbamidomethyl C, TMT6plex K and peptide N-term; variable Oxidation M, Deamidated N/Q, Acetyl protein N-term"}`

Reason: no-sample-map. The deposit has four raw files (C1, C2, T1, T2). The PRIDE protocol says the gel bands came from one heat-treated and one control sample of each of two species (Acacia confusa and Vachellia farnesiana), but nothing read ties file number 1 or 2 to a species. The preprint that may state it (doi:10.1101/2024.10.07.617047) could not be read: bioRxiv rate-limited the full-text page (HTTP 429, error code 1015) twice, seven minutes apart.
Unblock: retry the preprint full text and its supplement later (unblock_by: retry); if they do not give the species of C1, C2, T1 and T2, ask the submitter for that table.

Checked:
- PRIDE record and file list: no sample attributes per file; organism field lists only Acacia confusa although the protocol names two species.
- Europe PMC search: found the preprint record and abstract only. Its full text and supplement were not requested from another host after the bioRxiv refusal.
- Mascot result files (9 of 10 read; F012792 failed to download, connection reset): query files are C1/C2/T1/T2.mgf; no species or sample label. Every plant search uses a mixed Acacia database, so protein hits do not label the species of a file (both Vachellia and Acacia confusa proteins are reported).
- First 256 kB of each raw file: Orbitrap Fusion, vial positions RC1 (C1), RC2 (T1), RC3 (C2), RC4 (T2), method name "update_HCD_1hr_60ms"; no species in the strings read.

For a later annotation:
- C/T presumably mean control/heat treatment (file names plus the protocol); no source read states the legend.
- Mascot parameters: trypsin, 2 missed cleavages, 5 ppm, 0.1 Da, fixed Carboxymethyl (C), variable Deamidated (NQ) and Oxidation (M).
- The protocol states a 3 h gradient; the acquisition method name says 1 h.
- F013293.dat is an unrelated search (Gmass_H2O.mgf, another organism database).

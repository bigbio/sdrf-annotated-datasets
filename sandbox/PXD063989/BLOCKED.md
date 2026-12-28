# PXD063989: Paulinella chromatophora LOPIT-DC spatial proteomics (TMT 11-plex)

Reason: no-channel-map. No source read states which TMT channel holds which of the 10 differential-centrifugation fractions or the whole-cell lysate.
Unblock: Take the channel assignment from the Methods or supplement of https://doi.org/10.1016/j.cub.2026.08.063, or from the submitter.

## What is established

- 32 raw files: four biological replicates (independent cultures), each with 8 peptide fractions. Repl1 = LM08833-40, Repl2 = LM08841-48, Repl3 = LM08849-56, Repl4 = LM08857-64, fractions 1-8 in file order (study definition in Repl1.pdResult; raw header sample names HPF<fraction>-<replicate> agree).
- TMT 11-plex, Orbitrap Fusion Lumos, SPS-MS3.
- Sequest HT (Proteome Discoverer 2.4.1.15): trypsin, 2 missed cleavages, 10 ppm / 0.6 Da; fixed Carbamidomethyl (C) and TMT6plex (K, peptide N-term); variable Oxidation (M), Acetyl, Met-loss and Met-loss+Acetyl (protein N-term).

## What was checked

- PRIDE record and file list; Repl1.pdResult (study definition, processing workflow); Repl1.mzid; headers of all 32 raw files.
- Publication: abstract only. Full text and supplement were not retrieved (not in Europe PMC; publisher returned HTTP 403). No preprint or code repository was found.
- The linked PXD067741 is a separate gel-band carboxysome experiment; only its record and file list were read.
- The deposit holds a submitter SDRF.sdrf.tsv. It was not opened (deposited SDRF files are not used as evidence). A curator may wish to weigh it as the submitter's statement.

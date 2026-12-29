# PXD083232: BLOCKED

Reason: metadata-missing - the cell line (or other human cell source) of the pull-down input is not stated in any readable source, so characteristics[organism part] cannot be filled.

Unblock: read the Methods of "Ubiquitin Thr12 phosphorylation regulates chromosome segregation via MCAK/KIF2C" (Stavrou, Xie, Penengo; Nature Communications listing dated 23 Dec 2026) once nature.com serves it or it is indexed in Europe PMC, or ask the submitter which cells supplied the lysate.

## What is already established (reuse on retry)

- Sample map: 12 raw files, four baits x three replicates (Ub, pUbT12, pUbT14, pUbT12T14), named in the file names, raw headers and Mascot titles; PRIDE states triplicate biological samples, label-free.
- Instrument (raw headers): Orbitrap Fusion Lumos. DDA, HCD 35% fixed collision energy, ion-trap MS2. The method summary was identical in all 12 headers.
- Search (all 12 .dat files): Trypsin, 2 missed cleavages, 10 ppm precursor, 0.6 Da fragment; Carbamidomethyl (C) fixed; Acetyl (Protein N-term), Deamidated (NQ), Oxidation (M), Phospho (ST) variable.
- Conflict: the PRIDE protocol text lists different variable modifications (methylation, di-glycine on K, no phospho).

## Sources checked

PRIDE record and file list; parameter blocks of the 12 Mascot .dat files; headers of the 12 raw files; Europe PMC, PubMed, Crossref, DataCite and web search for the publication. The Nature Communications listing page answered HTTP 503 on each try (last 2026-12-28T20:47:41Z). No supplement or code repository could be reached without the article.

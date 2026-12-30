# PXD000058: blocked, no SDRF built

Reason: no-channel-map. This is a 2-plex SILAC study (light and Arg10/Lys6 heavy). No source that could be read states which culture condition carries the heavy label and which the light label in any run.
Unblock: the Methods section of Kliemt et al. 2013 (doi:10.1021/pr300640h), or a statement from the authors, giving for each raw-file group (366_6, 369_9, 384_6, each H_Koll and Koll_KH31) the condition in the heavy and in the light channel, and whether any replicate was label swapped.

## What was established
- Human mesenchymal stromal cells under osteogenic differentiation on collagen I matrices with hyaluronan (Hya) or sulfated hyaluronan (HyaS3); quantitative proteomics (PRIDE record, paper abstract).
- 30 Thermo RAW files: prefixes 366_6, 369_9, 384_6, each with H_Koll_1-5 and Koll_KH31_1-5.
- MaxQuant 1.2.0.18 (parameters.txt, summary.txt): multiplicity 2, heavy labels Arg10 and Lys6, Trypsin/P, 2 missed cleavages, Carbamidomethyl (C) fixed, Oxidation (M) and Acetyl (Protein N-term) variable, FTMS 20 ppm, ITMS 0.5 Da.
- The headers of the three RAW files read by range request (366_6__H_Koll_1, 366_6__Koll_KH31_1, 384_6__H_Koll_5) name an LTQ Orbitrap Velos. The PRIDE record says LTQ Orbitrap. No label assignment was seen in those headers.
- The supplement reports three replicates (Supplemental Figure 1 calls them biological replicates).

## Why the channel map is not established
- Supplementary Tables 4-10 report Log2(H/L) but do not say which condition is H or L.
- Supplemental Figure 2 labels its axes log2(ratio Col I/Hya), log2(ratio Col I/HyaS3) and log2(ratio HyaS3/Hya). The axis order does not say which state was isotope labeled, and reading it against the H/L column header would be an inference.
- The meaning of the filename tokens H_Koll, Koll_KH31 and the numeric prefixes is not defined in any source read. No replicate or donor assignment is assumed from them.

## Sources tried
- PRIDE record, file list, parameters.txt, summary.txt, proteinGroups.txt (header). peptides.txt and modificationSpecificPeptides.txt were downloaded but not searched.
- Europe PMC (abstract only); Unpaywall and OpenAlex report no open copy.
- ACS supplement on figshare (S1-S10): the two PDFs' figures, and the workbooks (leading rows and a keyword search).
- Web search, two queries; ResearchGate publication page returned HTTP 403 and was not retried.
- `sdrf-tools channel-evidence` assembled only summary.txt and the PRIDE record; neither states the map.

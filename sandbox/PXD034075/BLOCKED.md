# PXD034075 - BLOCKED

## Reason
The deposit contains no mass-spectrometry raw data. PRIDE holds 8 Xcalibur sequence files (.sld, 2-13 kB,
categorised "RAW") and one search-result archive, ZSDX-ChenBH-iTRAQ-20201014.zip (.msf, .msfView, .pdResult,
.pdResultView, .pdStudy, .pdStudy.bak; no .raw, .mzML or peak list). The PRIDE file API and the FTP directory
listing agree. No data file exists that comment[data file] could name, so no SDRF was built.

## What would unblock it
The submitter deposits the 16 fraction raw files that the Proteome Discoverer study lists as its inputs:
20201004-ChenBH-iTRAQ-F01_20201012200658.raw and 20201004-ChenBH-iTRAQ-F02.raw to -F16.raw.

## Already established (reusable once raw files are public)
- Study: serum, Homo sapiens, iTRAQ 8plex, one plex, 16 high-pH fractions, Q Exactive, Easy-nLC 1200,
  60 min gradient, DDA, HCD NCE 30. PMID 36105101, DOI 10.3389/fgene.2022.765637.
- Samples: 3 isolated MMA patients (MUT variants; 16, 10 and 1.5 months) and 3 healthy controls
  (3, 6 and 4 years). Main-text Table 1. Sex of these six is not given there.
- Search: Proteome Discoverer 2.1; 10 ppm precursor, 0.05 Da fragment; Carbamidomethyl (C) and
  iTRAQ8plex (N-term, K) fixed; Oxidation (M), Acetyl (protein N-term), Deamidated (NQ), Glu->pyro-Glu and
  Gln->pyro-Glu variable. The paper says digestion was "proteolytic (1:50)"; confirm the enzyme from the
  raw-data search output (the paper text does not name it).
- Channels with signal: 113-118 (six samples). 119 and 121 are near empty (median protein abundance in
  Table S4: 113-118 about 600-710, 119 about 25, 121 about 6.5).
- Group per channel: controls 113, 114, 115; MMA 116, 117, 118. This is a reconstruction, not an author
  statement: of the 20 possible 3-versus-3 splits of channels 113-118, only this one reproduces the logFC
  values of Table S2 ("DEPs MUT vs Con") from the normalized abundances of Table S4 (94 proteins,
  r = 1.0000, median absolute difference 0.0000; next best r = 0.79).
- Still unknown: which individual (001-006) is in which channel within each group. Ask the authors.
- The .pdStudy labels 113 "Control" and 114-121 "Sample"; these are quantification defaults, not a sample map.

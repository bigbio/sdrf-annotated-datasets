# PXD020474 - BLOCKED

**Project:** Systems biology of blood and tissue for comprehensive analysis of immune response to hepatitis B vaccine
in adults (human white blood cells and plasma; reductive dimethyl triplex; Bruker impact II).
Publications: https://doi.org/10.3389/fimmu.2020.580373 and https://doi.org/10.3389/fimmu.2020.578801.

## What the deposit contains
71 Bruker `.d.7z` files and two MaxQuant protein tables (https://www.ebi.ac.uk/pride/archive/projects/PXD020474).

- `QC_HVP_{WBC,PLS}_GR<participant><A|B>[-rep]_...` (49 files): participants GR01, 04, 09, 10, 11, 13, 15, 17, 18, 19.
- `QC-HVP-<A..J>_B<n>_...` and `QC-HVP_plasma-<A..J>_C<n>_...` (20 files): no participant in the name.
- `QC-HVP-test_E1_...` (2 files).

## What is established
- The header rows of `GR01040910111315171819.txt` and `GR0203050607.txt` give, for every MaxQuant experiment number and
  channel (`Intensity L/M/H n`), the compartment (WBC or plasma), the participant (GRxx) and the visit (3 to 7).
  Each participant has two triplexes per compartment, sharing one visit in the H channel.
- The companion paper (Figure 1) puts the proteomics samples at days 0, 1, 3, 7 and 14.

## Why no SDRF is proposed
The raw-file to experiment-number key is not stated.

- The tables number the experiments but do not name the raw files. For the 20 `QC-HVP-<A..J>` files nothing says which
  participant or triplex a letter is. That these are GR02, 03, 05, 06 and 07 is only an inference by elimination.
- For the `GR..A` / `GR..B` files, A = first triplex and B = second triplex of that participant is a reading of the
  names. A swap would exchange the visits of the L and M channels.

## What was tried
PRIDE record and file list; both deposited tables; the full text of both papers; the companion paper's supplement
(PDF text searched; first rows of the 14 Excel tables); the PMC open-data listing of the methods paper (no
supplementary files); no data or code repository linked for proteomics was found in the text searched. In
`QC-HVP-A_B1_01_5762.d.7z`, `SampleInfo.xml` gives only the sample ID `QC-HVP-A`, plate position B1 and the method
names; it names no participant or visit. The other archives' internal metadata were not read. PubMed E-utilities was
refused by the session network policy and was not used further.

## What would unblock it
The MaxQuant `experimentalDesign.txt` / `mqpar.xml` / `summary.txt` of the two searches, or a sample sheet from the
authors, linking each raw file to its experiment number (or to participant and visits per dimethyl channel).
The meaning of visits 3 to 7 as days 0, 1, 3, 7 and 14 should be confirmed at the same time.

# PXD008639: BLOCKED (no channel map)

Thermal proteome profiling of Jurkat cells, TMT10, Savitski et al., Cell 2018. 22 raw files: two plates (P0113360, P0113370) with 11 fractions each (B02-B12).

**Reason.** The ten channels are ten heating temperatures. The paper gives the range (40.0 to 66.3 C) but neither the ten values nor their channels, and refers to earlier work for the protocol. A layout from another study was not transferred, and the order was not inferred from the melting behaviour.

**To unblock (a curator can do this).** Open `Savitski et al Figure 5.zip` at https://doi.org/10.17632/8pzhg2tdyb.1 in a browser; it holds `Supplementary Dataset 6_reference_melting curves.xlsx`. Automated download is stopped by a bot check (HTTP 403). It may name the temperatures; if not, ask the submitter.

## Checked
- PRIDE record and file list, paper text, supplements mmc1-mmc6, headers of the Mascot .dat files, raw header of one file per plate.

## Known for a later annotation
- Jurkat (ATCC TIB-152, male); vehicle-treated, heated in parallel for 3 min; lysis in PBS with 0.8% IGEPAL CA-630.
- Raw headers: Q Exactive Plus, HCD, NCE 33, MS1 375-1200 m/z, top 10, 120 min method. PRIDE lists Q Exactive and Fusion Lumos.
- Mascot: Trypsin/P, 10 ppm and 0.02 Da; fixed Carbamidomethyl C and TMT6plex K; variable Acetyl protein N-term, Oxidation M and TMT6plex N-term.

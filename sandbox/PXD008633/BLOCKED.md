# PXD008633: BLOCKED (no channel map, no run-to-sample map)

HSP90 inhibitor 17-AAG in Jurkat cells, multiplexed proteome dynamics profiling (dynamic SILAC plus TMT), Savitski et al., Cell 2018. 152 raw files in 7 plate series.

**Reason.** The PRIDE record gives the SILAC direction of two channel blocks (126-128H light to heavy, 129L-131 heavy to light). No source read says which channel is vehicle or 17-AAG at 6, 8, 16 or 24 h, which channels of the TMT10 set are used (files are named TMT8), or which series is whole proteome and which Kinobeads.

**To unblock (a curator can do this).** Open `Savitski et al Figure 5.zip` (62 MB) at https://doi.org/10.17632/8pzhg2tdyb.1 in a browser. It holds `Supplementary Dataset 4_17AAG.xlsx`. The Figure 4 archive of the same record contained the channel table used for PXD008628. Automated download is stopped by a bot check (HTTP 403).

## Checked
- PRIDE record and file list; paper text and Figure 1 (a generic scheme with treatments 1-4, no compounds or times); supplements mmc1-mmc6.
- Headers of the Mascot .dat files: search settings and file path only.
- Raw headers of one file per series: method only, no sample name.

## Known for a later annotation
- Jurkat (ATCC TIB-152, male), 10 uM 17-AAG or DMSO.
- Series: 0231 P73995 (25 fractions), 0255 P75169 (25), 0255 P75177 (25), 0257 P75318 (25), 0258 P75309 (17), 0259 P75285 (17), 0259 P75293 (17). `0255_F1_R3_P75169B14` is a second run of fraction B14.
- Q Exactive, HCD, NCE 33, MS1 375-1200 m/z, isolation 1.0 m/z; MS2 resolution 35,000 in series 0231 and 17,500 in the others. PRIDE also lists a Fusion Lumos, which none of the headers read shows; the paper states 35% NCE.
- Mascot: Trypsin/P, 4 ppm and 0.02 Da (the paper says 10 ppm); fixed Carbamidomethyl C (series P75169 also TMT6plex K); variable Acetyl protein N-term, Oxidation M, Lys+8, Lys+8 with TMT, Arg+10, TMT6plex K and N-term.

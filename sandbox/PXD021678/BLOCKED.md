# PXD021678: BLOCKED

Reason: no-channel-map. Every run is a TMT6plex with signal in all six reporter channels, but only three channels per run can be assigned to a sample. The other three (127, 128, 129 in the C3H/10T1/2 runs; 128, 129, 130 in the embryo runs) carry samples that neither the paper nor the deposit names.

Unblock: The submitter or corresponding author provides the sample in TMT channels 127, 128 and 129 of 20150512_C10T12_IP_rep1/rep2.raw and in channels 128, 129 and 130 of 20170830_mouse-embryo-E11.5_TMT1/2/3.raw, or states that those channels hold samples outside this study (and what material they are).

## Established (usable once the three missing channels are known)

| Runs | 126 | 127 | 128 | 129 | 130 | 131 |
|---|---|---|---|---|---|---|
| 20150512_C10T12_IP_rep1, rep2 (C3H/10T1/2 lysate; biological replicates 1, 2) | 4xS1m control | unknown | unknown | unknown | a9 P3-4xS1m | a9 P4-4xS1m |
| 20170830_mouse-embryo-E11.5_TMT1, 2, 3 (FVB E11.5 embryo lysate; biological replicates 1, 2, 3) | 4xS1m control | a9 IRES180-4xS1m | unknown | unknown | unknown | HCV IRES-4xS1m |

- C3H/10T1/2 runs: Figure 3C of the paper (PMID 33202249) labels the control, a9 P3 and a9 P4 samples 126, 130 and 131. The protein ratios of Table S4 agree: 130/126 and 131/126 of the deposited .msf of the same replicate give the highest correlation with P3 and P4 (r = 0.78-0.95 over proteins with at least 3 PSMs), after a constant normalisation offset.
- Embryo runs: not printed in the paper. Reconstructed from the deposited .msf reporter intensities against Table S5: 127/126 reproduces a9 IRES180/4xS1m and 131/126 reproduces HCV IRES/4xS1m for TMT1, TMT2, TMT3 = replicates 1, 2, 3 (median absolute log2 difference 0.002-0.012; the next best channel pair for the same column is above 0.3).
- The other channels are not empty. Example, embryo TMT1, reporter intensity summed over identified PSMs: 126 4.2e6, 127 8.5e6, 128 6.9e6, 129 6.4e6, 130 5.6e6, 131 2.0e7. They are therefore not declared or observed as unused.
- Search settings (from the .msf): Proteome Discoverer 1.4, Mascot, SwissProt mouse, trypsin, 1 missed cleavage, 10 ppm, 0.8 Da; fixed TMT6plex (K, N-term), Carbamidomethyl (C); variable Deamidated (NQ), Oxidation (M). HCD. Instrument (paper, PRIDE): LTQ Orbitrap Elite. One fraction per replicate.

## Sources tried

- PRIDE project record and file list (5 .raw, 5 .msf; no sample sheet).
- Paper full text (PMC7769145 via NCBI efetch), main PDF and supplement (mmc1, mmc4 PDFs; mmc2 = Table S4, mmc3 = Table S5) from the publisher's content server. Tables S4 and S5 report only P3, P4, a9 IRES180 and HCV IRES against 4xS1m.
- All five deposited .msf files: the quantification method is the default TMTe 6plex with ratios of every channel to 126 and no sample names.
- Mendeley Data 45zmm935g2 (10.17632/45zmm935g2.1): figure source PDFs; the text of Leppek_F3.pdf and Leppek_SF2.pdf has no TMT channel labels (the other files were not opened).
- Europe PMC full text and supplementaryFiles: unavailable (HTTP 500; article not open access). PMC supplement links returned a download interstitial and were not pursued.

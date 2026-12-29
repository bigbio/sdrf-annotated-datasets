# PXD039409 - BLOCKED (no SDRF)

MALDI MS imaging (MS1 only) of 12 FFPE sections: 6 CRC primary tumours (PRIM_1-6.img) and 6 liver metastases (MET_1-6.img), Analyze 7.5.

Why blocked
- ms-imaging template (the matching one) requires comment[scan pattern]; only "not applicable" is allowed as a reserved word, and the acquisition is a raster scan. No reachable source states the pattern (PRIDE record, .hdr/.t2m files, MSIreg 2024 PMC11530229; the preprint 10.20944/preprints202302.0363.v1 full text is unavailable: www.preprints.org refused).
- ms-proteomics requires comment[proteomics data acquisition method] under PRIDE:0000659, which has no MS1-imaging term (PRIDE:0000631 is rejected by the validator; DDA would be false).

Established (reuse when unblocked)
- Instrument 4800 Plus MALDI TOF/TOF (MS:1000652, PRIDE record; MSIreg agrees); trypsin; CHCA matrix; 6 um sections (PRIDE protocol).
- Step size 150 um, m/z 800-2500 (MSIreg case study 1; .t2m axis 799.8-2509.4).
- Positive polarity: PRIM_1.img mean spectrum (first 60 MB, upper-half intensity pixels) shows the four calibrants at [M+H]+ (Angiotensin I, Substance P, Glu-Fib, ACTH 18-39; apex within 0.06 Da, 7-36x local median), not at [M-H]- (1.1-1.3x).
- Primary = colorectum / MONDO:0005008; MET = liver, same disease. PRIM_n/MET_n patient pairing is only implied by numbering: do not assign individual.

To unblock: the authors' scan pattern (preprint Methods), or a template that allows "not available" for scan pattern.

Rechecked with the NIH open-access bucket: the preprint (Europe PMC PPR620040) has no PMC ID and a title search found no published PMC version. Block unchanged.

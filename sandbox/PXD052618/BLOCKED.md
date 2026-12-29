# PXD052618: blocked (failed-review)

Photosystem II repair complex of Chlamydomonas reinhardtii, excised gel bands (4 runs: 2 MALDI-TOF/TOF fid files, 2 Q Exactive files).

The SDRF validates and the reviewers confirmed the sample and file mapping, but it failed two independent reviews, the limit for this batch. The findings of the first review are repaired. Open findings of the second review:

- comment[dissociation method] and comment[ms2 mass analyzer], TEF14_fid and PRF1_fid (important): both fid files hold an MS1 reflector spectrum. The reviewer fitted a time-of-flight calibration to the precursor lists of the matching Mascot files: range m/z 700-4994, 40 of 100 and 31 of 80 precursors within 30 ppm, against 0-3 for shifted lists. Correction: `not applicable` in both cells; the LIFT spectra exist only as peak lists in the .dat files.
- Manifest limitation on the fid files (minor): it says that MS or LIFT cannot be read from them; correct it as above.
- comment[ms1 scan range] and comment[chromatography duration] are left out (minor): 300-1600 m/z, 4799.6 s (row 3) and 4799.8 s (row 4) from the raw headers; 700-5000 m/z for the MALDI spectra from Methods.

Unblock: apply these corrections and have the result reviewed once more.

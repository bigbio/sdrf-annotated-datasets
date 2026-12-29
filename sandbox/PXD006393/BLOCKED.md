# PXD006393: BLOCKED

## Reason

The sample behind each deposited MALDI spectrum cannot be established.

- The study is a 2D-DIGE experiment on mouse lung (BALB/c, female, 10-12 weeks; S. pneumoniae TIGR4 or PBS, 24 h and 48 h). The mass spectrometry is peptide mass fingerprinting of spots excised from silver-stained 2D gels.
- The deposit has 92 Bruker spot folders (spots 1-91 and 2b) inside one archive, MSspectra_ordered.zip.
- The paper says only "Selected spots were excised from 2D gels". Neither the paper, its supplements nor the deposit says which gel a spot came from, so its time point and biological replicate are unknown. It also does not say whether one gel, several gels or a preparative gel was used.
- Supplementary Figure 1S shows 24 gel images (Mouse 1-3, Gel 1-4, 24 h and 48 h) without pick marks. Supplementary Table 1S gives fold changes per spot at both time points, not the gel picked.
- Each DIGE gel carries a PBS sample, an infected sample and a pooled Cy2 internal standard. A spot cut from such a gel is a mixture, so infection status is not a property of an MS run. The paper does not say that the picked gels were DIGE gels rather than separate preparative ones.

One source name for all files would assert that all spots came from one sample. One source per spot would assert 92 distinct biological samples. Neither is supported, so no SDRF (also no partial one) was written.

## Sources checked

- PRIDE record, file list and README.txt for PXD006393.
- Full text of PMID 29867838 / PMC5952171 (doi 10.3389/fmicb.2018.00928).
- Supplements: Presentations 1-4 (Europe PMC supplementaryFiles); Presentations 5-6 and Tables 1S-2S (figshare copies of the article supplements).
- MSspectra_ordered.zip (file listing, acqus headers, Mascot .dat parameters), figurafinal1.tif (labelled representative 24 h and 48 h images).
- Existing datasets/ and sandbox/: no entry for PXD006393.

## What would unblock it

A statement from the submitters or authors giving, for each spot (1-91, 2b), the gel it was excised from (mouse replicate, gel number, time point) and what was loaded on that gel (DIGE mixture or preparative sample, and which samples). They should also confirm whether each "biological replicate" is one mouse or a pool of three.

## Notes for a later annotation

- Instrument: raw headers say ultrafleXtreme (PRIDE record lists "ultraflex").
- Mascot .dat peptide tolerance differs between spots (ppm: 100 in 42, 150 in 39, 50 in 4, 20 in 3, 200 in 2, 25 in 1, 60 in 1). The paper says 100 ppm, the PRIDE record 150 ppm. Take tolerance per run.
- Database: .dat files show NCBIprot with taxonomy Mus musculus in 91 of 92 (the paper says no taxonomy restriction).
- Modifications in .dat: carbamidomethyl (C) and oxidation (M) entered as variable in 91 files, oxidation only in 1 (the paper calls carbamidomethyl fixed).
- Digest: trypsin; alkylation: iodoacetic acid per the paper's in-gel digestion text.

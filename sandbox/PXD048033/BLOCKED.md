# PXD048033 - BLOCKED

**Project:** SPATEs promote the survival of Shigella to the plasma complement system upon local hemorrhage and bacteremia
**Publication:** PMID 39475654, PNAS 2024, doi 10.1073/pnas.2319951121 (PMC11551430)
**Reason:** no public source states which sample each of the six deposited RAW runs holds. The four runs 2022_S18_Lorine_Shigella-InGel_L1 to L4 are not described anywhere (the paper mentions only gel bands "Band 1 and Band 2" from the SigA/SepA plasma digests and bacterial culture supernatants of three strains, Fig. 2A, without a run table). The two 2023_S01 runs (SepA-Pwout3_dil4, SigA-Pwout3_dil4) carry unexplained name codes (Pwout3, dil4) and no source says which band (1 or 2) or control they hold.
**Unblock:** the submitters (PRIDE contact / corresponding author) provide a table of raw file to sample (strain or treatment, gel band, replicate).

## What was checked

- PRIDE record and file list (https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD048033 and /files/all): 6 RAW, 6 PEAK (mgf), 6 RESULT (mzid), 6 SEARCH (dat); Q Exactive (Plus), Mascot, trypsin, in-gel samples, organism human plasma plus Shigella sonnei database
- Europe PMC full text and supplementary PDF (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11551430/fullTextXML and /supplementaryFiles): methods describe the digestion and LC-MS/MS generically; SI Appendix has no run table; the paper states the deposit was still being validated
- mzIdentML files (6): confirm file names, Mascot search, Trypsin/P, up to 3 missed cleavages; variable Acetyl (protein N-term), Carbamidomethyl (C), Oxidation (M) for L1-L4 (parent 10 ppm, fragment 0.2 Da, Shigella sonnei + human Swiss-Prot) and additionally Phospho (S, T) for the 2023 runs (parent 10 ppm, fragment 0.02 Da, Swiss-Prot 2022_05)
- Not usable: mapping by inference from protein content or run order (maintainer standard)

Draft facts (not an SDRF): organism for the 2022 runs could be Shigella sonnei and/or human plasma, which is itself unestablished.

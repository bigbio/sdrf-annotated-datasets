# PXD018000: BLOCKED

Reason: no-sample-map. Nothing in the sources read says which immunoprecipitation (bait, control or mutant background, replicate) any of the 305 RAW files belongs to.
Unblock: The submitter supplies a table of RAW file name to IP sample (bait and tag, control strain, genetic background, biological replicate, gel lane and slice), and says whether the TMT raw files are part of this deposit and, if so, which they are with their channel map.

## What was found

- The deposit has 305 RAW files and 305 Mascot .dat files. Names give a submission number (NCB2829, NCB3099, NCB3133, NCB3321, NCB3686, NCB3688) and a plate well (A1 to H10), consistent with in-gel slices. Neither is linked to a sample.
- The headers of the .dat files and RAW files sampled (one or two per submission number) name only the file path, not the bait or strain.
- The article (PMID 32350248, PMC7190641) describes IPs of ACTL-1-FLAG, PIK-1-Myc, MALT-1::GFP and NFKI-1::GFP with their controls, and a TMT comparison of NFKI-1::GFP IPs. Its Supplementary Data 1 and Source Data give spectral counts per IP, with no file or submission numbers. A text search for those numbers in the article XML, supplementary files 1 to 5, 7 to 9 and the Source Data (file 11) found none. Supplementary file 6 was not downloaded.
- Submission numbers do not establish bait, control or replicate, so no mapping was inferred from them or from search hits.

## Facts for a later annotation (from sampled files only)

- Instruments differ: RAW headers of one NCB2829 and one NCB3321 file name Q Exactive Plus; one file each of NCB3099, NCB3133, NCB3686 and NCB3688 names LTQ Orbitrap Velos. The PRIDE record lists only the Velos.
- Mascot settings differ between submissions (precursor 5 or 10 ppm; fragment 0.15 or 0.8 Da). Variable modifications in the sampled .dat files include Carbamidomethyl (C), Oxidation (M), Phospho (STY), in most also Gln->pyro-Glu, and on NCB3099 also GlyGly (K). No TMT modification appears in the sampled .dat files.

# PXD073053 (MSV000100468) - blocked


Study (PMID:41665933, PMC13043094): laser-microdissected submucosa and muscularis propria of ileum, 12 Crohn disease patients (strictured and non-strictured) and 8 colorectal cancer controls (healthy margin); TMTpro 18-plex, 4 sets x 20 fractions = 80 raw files; Orbitrap Eclipse FAIMS SPS-MS3.

Established from the deposit:
- PD study definition (first 2 MB of the two .pdResult files): Set1 = 230123_71-90 + 230208_34 (muscle), Set2 = 230201_05-14,23-31,84 (muscle), Set3 = 230201_37-56, Set4 = 230201_62-81 (submucosa), with fraction numbers.
- metadata/*TMT_sample_info.xlsx and the study definition: channel to sample number (odd = muscle, even = submucosa; Ref and Boost channels). Set4 channels 127N and 129C have no factor value in the study definition.
- Supplemental Table 1: clinical data per CD01..CTRL15.

Blocker: nothing states which sample number is which patient and tissue. The numbering was not assumed to follow patient order.
Possible route, not completed: match the per-sample protein values in the supplement (sheets 9CD/10CD, submucosa only, 22 proteins) against the abundances in the Set3/4 .pdResult (about 15 GB; MassIVE rate-limited the range reads). This would not by itself map the muscle channels.

Unblock: the sample-number to patient/tissue key from the authors.

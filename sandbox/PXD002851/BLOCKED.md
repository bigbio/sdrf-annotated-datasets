# PXD002851 - BLOCKED

Reason: the iTRAQ 8-plex channel-to-sample map cannot be established. The deposited set 1 search file has reporter signal in all eight channels, the linked paper assigns only 113, 115, 117 and 119, and the PRIDE record describes a different design (wild type and GsCBRLK-overexpressing leaves) from the paper (leaves and roots of cultivar Dongnong 50).

Unblock: the submitter provides, for each of sets 1-3, the sample in each of the eight channels (genotype, tissue, treatment, biological replicate) and states which study design and instrument apply.

## Checked

- PRIDE record: https://www.ebi.ac.uk/pride/archive/projects/PXD002851 . Title and description: GsCBRLK overexpression and wild-type soybean, NaCl, leaf tissue, iTRAQ 8-plex, three biological replicates. No channel table. Instrument: Q Exactive.
- Paper (PMID 27200046, https://europepmc.org/articles/PMC4850148): leaves and roots, 200 mM NaCl for 12 h; untreated leaf and root labelled 113 and 117, salt-treated 115 and 119; three sets. No genotype other than Dongnong 50. Instrument: LTQ Orbitrap Elite. The same paper's analysis text compares 115 and 119 with 113 and 117 for the leaf results.
- Deposit file list: three tar.gz raw archives, three .msf files and three report XML files. No design table.
- First member of each archive: set_1/Ji_Wei_1_3.raw, set_2/Ji_Wei_2_10.raw, set_3/Ji_Wei_3_9.raw.
- Report XML of the three searches: https://ftp.pride.ebi.ac.uk/pride/data/archive/2016/05/PXD002851/
- Set 1 .msf (sets 2 and 3 not opened): 12 raw files (Ji_Wei_1_1.raw to Ji_Wei_1_12.raw). Total reporter intensity is of the same order in all eight channels (4.3e10 to 7.1e10). Channel numbers 1-8 are read as 113, 114, 115, 116, 117, 118, 119, 121. On peptides of proteins annotated as RuBisCO, the total-normalised signal relative to 113 is 0.99 to 1.25 in 114-116 and 0.16 to 0.19 in 117, 118, 119 and 121; photosystem and light-harvesting proteins show the same split and peroxidases the reverse (about 3). This is consistent with 113-116 being leaf and 117-121 root, which is an inference from the data and does not say which channel is which genotype, treatment or replicate.
- Europe PMC search for PXD002851: the paper above and a 2026 reanalysis (PMC13799836) that describes the data as root data with 113/117 control and 115/119 salt. It is a third-party description, not the submitter's map.
- PXD002856 is a different study (root phosphoproteomics of two other cultivars).

# PXD019164 - BLOCKED (no TMT channel map)

PXD019164 is a PARTIAL submission from Donovan et al., Cell 2020 ("Mapping the Degradable Kinome", PMID 33275901): 24 Orbitrap Fusion Lumos raw files (esf_3308 to esf_3331) and one Proteome Discoverer 2.4 pep.xml. It is experiment wp-esf_152 (Key Resources Table), a TMT MS3 experiment in human MOLT-4 cells with DB0646, DB1114 and DB118430 at 1 uM for 5 h, each alone and together with the p97 inhibitor CB-5083 (5 uM), per Table S1; the general protocol adds DMSO in biological triplicate.

Reason: no source read says which TMT channel holds which sample. The protocol speaks of "10, 11 or 16-plex" labeling across 50 experiments; the deposited pep.xml names the quantification method "TMT 11plex_UA280170" but no channel samples. An SDRF would require an invented channel map.

Unblock: the submitter provides the channel assignment of wp-esf_152 (every DMSO replicate and treatment, and any empty channel), for example the Proteome Discoverer study design.

Checked: PRIDE record and file list; article full text (PMC); publisher supplements mmc1 (volcano plots, searched for the experiment), mmc2 (chemistry), mmc3 to mmc12 (Tables S1 to S10, searched for wp152; mmc7 is a literature table of kinase degraders); deposited pep.xml (partial reads); header of esf_3308.raw (method name and experiment name only). Not read: the data of the authors' web database (proteomics.fischerlab.org, JavaScript application). PMC supplement downloads returned an interstitial page and were not bypassed.

https://www.ebi.ac.uk/pride/archive/projects/PXD019164

# PXD069498: Extracellular Vesicles from the Probiotic Yeast Pichia kudriavzevii: Proteomic Characterization and Modulation of Immune and Defense Responses in an Induced Inflammation Model of Intestinal Epithelial Cells

Reason: PRIDE structured metadata registers TMT quantification (PRIDE:0000314) and TMT6plex-126 (MOD:01720), which contradicts the primary evidence: PMC13029604 Methods, the PRIDE protocol prose, the deposited Proteome Discoverer search (Pichia_UNIPROT.msf workflow.xml — no reporter-ion quantifier or TMT modification), and 74,739 raw MS2 spectra (PK1_8.raw, PK1_BIS8.raw) prove a label-free analysis. Because sdrf-tools rules --record currently hard-blocks label-free SDRFs whenever PRIDE metadata lists TMT, this validated 32-row label-free draft is staged in sandbox/ pending PRIDE record correction or an evidence-backed rule waiver.

Unblock: Correct PRIDE PXD069498 quantificationMethods/identifiedPTMStrings metadata (remove erroneous TMT tags) or add an evidence-backed label-waiver mechanism in sdrf-tools rules.

## Checked

- `https://www.ebi.ac.uk/pride/archive/projects/PXD069498` (repository)
- `https://pmc.ncbi.nlm.nih.gov/articles/PMC13029604/` (publication)
- `https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD069498/Pichia_UNIPROT.msf` (search-output)
- `https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD069498/PK1_1.raw` (raw-file)
- `https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD069498/PK1_2.raw` (raw-file)
- `https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD069498/PK1_5.raw` (raw-file)
- `https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD069498/PK1_8.raw` (raw-file)
- `https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD069498/PK1_16.raw` (raw-file)
- `https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD069498/PK1_BIS1.raw` (raw-file)
- `https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD069498/PK1_BIS2.raw` (raw-file)
- `https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD069498/PK1_BIS5.raw` (raw-file)
- `https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD069498/PK1_BIS8.raw` (raw-file)
- `https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD069498/PK1_BIS16.raw` (raw-file)
- `https://pmc.ncbi.nlm.nih.gov/articles/PMC11011881/` (publication)
- `https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=4909` (ontology)
- `https://github.com/bigbio/proteomics-metadata-standard` (specification)

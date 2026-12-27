# PXD045247: BLOCKED

## Reason
No public source shows whether the three runs per arm (MSP2300109_1_1 to 1_3, control peptide; MSP2300109_2_1 to 2_3,
pLeu peptide) are independent pull-downs, repeat preparations or injections. The source names in the draft SDRF
(suffixes rep1 to rep3) are therefore provisional. Collapsing each arm into one sample is not supported either.
The SDRF must not be moved to `datasets/` in this state.

## What would unblock it
A statement from the submitters or corresponding author on what the three runs per arm are.
- Independent pull-downs: keep the source names and add `characteristics[biological replicate]` 1 to 3.
- Repeat measurements of one sample: one source name per arm and `comment[technical replicate]` 1 to 3.

## Public sources checked
- PRIDE project record and protocols: no replicate statement.
- Deposited search file MSP2300109_2_vs_1.msf: one sample ID per file, a user-defined factor "Rep" 1 to 3, empty
  ReplicateGroup.
- Raw file headers: six vial positions (D1 to D6), sequential acquisition; neither shows biological independence.
- Article (PMC11589143, doi:10.1038/s41467-024-54680-6): the Fig. 1 legend gives independent repeats for panels b, d,
  f and g, not for the proteomics panel c. The Methods mention "both experimental replicates", which does not match
  three runs per arm.
- Reporting summary: refers to the figure legends for biological replication.
- Source Data file: no sheet for Fig. 1c.
- Supplementary Data 1: per-file abundances labelled as in the search, no description of the replicates.
- Peer review file: the passages on Fig. 1 that were read concern bait controls, not proteomics replicates.
- A web search found no preprint of the article.

## Established
All six deposited raw files are covered, with arm assignment, instrument and search settings supported by public
evidence. The draft SDRF, evidence manifest and provenance record are kept alongside this file.

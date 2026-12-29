# PXD009371 - BLOCKED

Reason: no-channel-map. The study is one TMT 10-plex set (five wild-type and five ofd1-deletion Schizosaccharomyces pombe cultures, 24 fractions), but no readable public source says which reporter channel holds which sample. The protocol states that pairing and labelling order were randomized.

Unblock: the submitter (or a readable copy of the preprint or its supplement, doi:10.1101/363747) provides the table of the ten TMT channels to genotype and biological replicate.

## Checked

- PRIDE record and file list (https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD009371): 24 raw fraction files and one .msf; no sample sheet or design file; no publication linked.
- Deposited search result https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/03/PXD009371/141002_EspenshadeP_GH_TMT_10Plex_WithXtract.msf (read by HTTP range requests): FileInfos, ProcessingNodeParameters, CustomDataFields, WorkflowInfo. The quantification method has generic channel names (126 to 131), every ratio is against 126, and there are no sample or group names.
- Europe PMC search: no record for PXD009371. The related preprint https://doi.org/10.1101/363747 (PPR7366) was found; its Europe PMC record has the abstract, which gives no channel map.
- Preprint full text: bioRxiv answered HTTP 429 (not read). Europe PMC fullTextXML and supplementaryFiles for PPR7366 gave no response. Figshare has no item for the DOI.

Reporter intensities (for example of the deleted gene product) were not used to assign genotypes: that would be an inference, not a stated map, and it would not give replicate numbers.

## Search settings recorded in the .msf, for a later annotation

- Proteome Discoverer 1.4 with Mascot; Trypsin, 1 missed cleavage; precursor 20 ppm; fragment 0.03 Da.
- Static: Carbamidomethyl (C), TMT6plex (K), TMT6plex (peptide N-term).
- Variable: Deamidated (NQ), Oxidation (M), Oxidation (P), Dioxidation (P).
- The record's protocol text calls carbamidomethyl and TMT dynamic; the search output lists them as static.
- Reporter quantification on HCD MS2 (FTMS).
- Instrument per PRIDE: Q Exactive (MS:1001911).

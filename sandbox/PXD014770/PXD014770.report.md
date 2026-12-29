# PXD014770: BLOCKED (duplicate study)

## Reason
PXD014770 deposits the same acquisitions as PXD014629, which is already annotated in
`datasets/PXD014629/PXD014629.sdrf.tsv` (41 rows, one per raw file). A second SDRF would
describe the same samples and runs twice. No SDRF, evidence manifest or provenance record
was written for PXD014770.

## Evidence checked
- PRIDE file listings of both projects
  (https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD014770/files/all and
  https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD014629/files/all):
  all 41 raw files of PXD014770 have the same name, size and SHA-1 checksum as the 41 raw
  files of PXD014629.
- Both projects have the same title, lab and submission month (PXD014629 submitted 2019-07-16,
  PXD014770 submitted 2019-07-26).
- The publication (Bettinger et al., J Proteome Res 2020, PMID 31801345, PMC7077757,
  DOI 10.1021/acs.jproteome.9b00505; author manuscript read via the PMC BioC service) names
  PXD014629 as the data accession. The PXD014629 PRIDE record lists this paper; the PXD014770
  record lists no publication.

## Differences between the two deposits (no new runs or samples)
- PXD014770 additionally deposits msms0rep1.txt, msms_0rep2.txt, msms10.txt, msms25.txt and
  msms40.txt, which are not in PXD014629 by checksum.
- The "0rep1" and "0rep2" labels of the evidence and proteinGroups tables are swapped. In
  PXD014770, evidence0rep1.txt covers Bettinger_0-1..0-8_19-074 and evidence0rep2.txt covers
  Bettinger_1001..1008_18-228; by checksum, PXD014629 gives those two files the opposite names.
  The existing PXD014629 SDRF follows the PXD014629 naming (1001..1008 = biological replicate 1),
  which is the accession the paper cites.

## Side observation on the existing PXD014629 SDRF (not changed here)
Its modification parameters list Carbamidomethyl, Oxidation and Protein N-term Acetyl only.
The paper's MaxQuant section also sets 18O methionine sulfoxide and 18O methionine sulfone as
variable modifications. It may be worth a separate review.

## What would unblock
Nothing is expected to, unless maintainers want redundant deposits annotated as aliases of an
existing accession, or the submitters show that PXD014770 is a distinct study.

# PXD009136: blocked

## Reason

No public source states which TMT 6-plex channel holds which sample. An independent review failed the file
on this point, and a second review after one repair pass failed it again. The dataset belongs in `sandbox/`, not `datasets/`. The SDRF here is an explicitly
**unverified draft**: it passes format validation, which says nothing about whether the channel assignment is right.

## What was checked

- The article (PMC7404260) and its supplement: figures S1-S6 and tables S1-S6. Figures S3a and S4 name three
  replicates per leaf type (IVP1-3 and IFP1-3, or R1-R3) without channels. Table S6 names metabolomics samples only.
- The PRIDE record and file list: 18 raw files and MaxQuantOutput.tar.gz; no sample sheet, study definition or mqpar.xml.
- The deposited MaxQuant output (parameters.txt, summary.txt, tables.pdf): reporter columns are numbered 0-5 only.
- The BioStudies entry S-EPMC7404260 (the same supplement zip), and Europe PMC, Zenodo and figshare searches:
  no further deposit found. The article's data statement names PRIDE (and a BioProject for the RNA-seq reads).

## The channel assignment is a hypothesis

The draft assigns TMT126-128 to initial vertical leaf petiole (IVP) and TMT129-131 to initial floating leaf
petiole (IFP). This was reconstructed from the data, not read from any source.

Evidence for it:

- MaxQuant reporter indices 0-2 and 3-5 form two anticorrelated clusters.
- Taking 0-2 as IVP reproduces the published IVP/IFP ratios of Table S3 (851 matched proteins, Pearson r 0.968,
  sign agreement 99.3 percent). A second, PSM-level reconstruction during review gave r 0.96 and held in all 18 files.
- The proteins validated by PRM (Figure S4), reported higher in IVP, are higher in indices 0-2.

What it does not establish:

- That reporter index 0..5 is TMT126..131. This is assumed; no mqpar.xml is deposited.
- Replicate identity. Which channel is IVP1, IVP2 or IVP3 (likewise IFP) cannot be recovered; the replicate
  numbers and source names in the draft are arbitrary channel order.
- Certainty about each single channel. The split is the best of the 20 possible 3-vs-3 splits, but splits that
  exchange one channel still correlate at r 0.954-0.958 (review reconstruction: next best 0.945), so the margin is small.
- Independence from the study's own results: it was fitted to the published ratios.

All columns that depend on the map are affected: source name, comment[label] pairing, biological replicate,
developmental stage, leaf type and the factor value.

## Other open points

- The published search (Mascot) and the deposited search (MaxQuant) differ: Acetyl (protein N-term) is in
  MaxQuant only, and the 10 ppm precursor tolerance is stated for Mascot only. Recorded as unresolved conflicts.
- Developmental stage is free text from the article's methods, not an ontology term.

## What would unblock it

A channel-to-sample sheet, or the search study definition / mqpar.xml with sample names, from the submitter
(contact on the PRIDE record) or the lab head, or published by them. It should say which TMT channel holds each
of IVP1-3 and IFP1-3, and whether each sample is a pool of petioles. Then update the draft, and send it for a
new independent review.

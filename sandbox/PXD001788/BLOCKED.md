# PXD001788: BLOCKED (no SDRF written)

## Reason
The sample behind each MS run cannot be established from the sources that could be read.

- The deposit holds 42 runs (one zip of mzXML spectra and one Mascot .dat per 2D gel spot, named by spot number).
- The samples are mouse serum (ProteoMiner-equalized) from CD38-/- and wild-type mice in several conditions
  (CIA with arthritis, CIA without arthritis, CFA-treated; the companion data article also describes steady state).
- The spots were cut from 2D-DiGE gels, on which several labelled samples and a pooled internal standard are
  combined. No source read says from which gel or gels, and so from which mice, genotypes or conditions, any spot was excised.
- GelimageSpotsMSMS.tif shows spot numbers on one gel image; it does not identify the samples on that gel.
- The .dat headers show two MALDI sample sets (24 runs from 2012, 18 runs from 2013) but no gel or animal.

Genotype, disease/treatment and biological source therefore cannot be assigned per file. One source per spot would
assert 42 distinct biological samples, and a single shared source would assert one common material. Neither is supported.

## Checked
- PRIDE record and protocols, full file list; all 42 .dat and 42 zip files downloaded (spectra not analysed; .dat headers and zip member names inspected); gel TIFF.
- Publication PMID 26175002, DOI 10.1002/pmic.201400536: abstract only. Europe PMC has no open full text, Unpaywall
  lists no open copy, the publisher page returned HTTP 403, figshare has no record. The supplement was not read.
- Companion data article PMC4731419 (DOI 10.1016/j.dib.2015.12.045): gives the DiGE design (four CD38-KO and four
  wild-type mice per condition, pooled internal standard of 16 samples) but not the gel of origin of the picked spots.
- Repository copies: CSIC (handles 10261/130571, 10261/130672) and the University of Granada thesis
  (handle 10481/31316) refused automated access; they were not read and no workaround was attempted.
- Related records PXD001799 (PMF) and PXD002071 (MS/MS of spots 269 and 500): same protocol, no gel of origin.
- Duplicate check: PXD001788 is not in the curated datasets folder. PXD001799 is, but holds different spectra.

## What would unblock it
A statement or table from the authors (or the paper's supplement or the thesis, read by a person) giving, for each
picked spot, the gel(s) it was cut from and the samples loaded on those gels (genotype, condition, animal or pool).

## Note for curators
The existing PXD001799 annotation lists each spot file as a separate sample. That rests on the same unresolved
spot-to-sample question and may deserve review.

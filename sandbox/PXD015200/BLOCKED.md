# PXD015200: blocked

Reason: it is not stated that the four experiments are biological replicates, and the isotopic labelling reagent (and so the light/heavy label terms) is not documented in any accessible source.
Unblock: the submitter confirms (1) whether Experiments 1-4 are independent biological replicates, (2) the labelling chemistry and the light and heavy reagents, and (3) which raw files (LETD_1 to LETD_8) belong to which experiment.

## What is established
- Mus musculus, RAW264.7 cells; legumain inhibitor LI-1 versus DMSO.
- LI-1 is the light channel and DMSO the heavy channel (column headers of the deposited supplementary table and of the article supporting tables).
- Eight raw files: LETD_1 to LETD_4 are named PreEnrichment (shotgun/preTAILS) and LETD_5 to LETD_8 are named TAILS.
- The supplementary tables report Experiment 1 to Experiment 4. The supporting information says ratios were calculated "for each replicate", without saying whether the replicates are biological or technical.
- Search (supplementary table notes): MaxQuant 1.6.0.1, 1 ppm precursor, 0.5 Da fragment, carbamidomethyl C, variable N-terminal acetylation, no enzyme constraint. These notes do not list the isotopic labels.

## What is missing
- Biological versus technical status of the four replicates.
- Labelling reagent. The abstract expands TAILS as "terminal amine isotopic labeling of substrates" but names no reagent in the accessible text.
- Raw file to experiment correspondence, including which PreEnrichment and TAILS files share a sample.

## Sources checked
- https://www.ebi.ac.uk/pride/archive/projects/PXD015200 (record, file list, LegumainpaperSupplementaryTables1-4_V2.xlsx)
- https://pubmed.ncbi.nlm.nih.gov/31774660/ (abstract of doi:10.1021/acs.biochem.9b00821)
- https://doi.org/10.1021/acs.biochem.9b00821.s001 and .s002 (supporting information and tables, via figshare)
- The article text is subscription-only and was not read. Europe PMC and OpenAlex list no open copy.

A person with access to the article methods may be able to resolve points 1 and 2 without the submitter.

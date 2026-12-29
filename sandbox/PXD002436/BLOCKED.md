# PXD002436 - BLOCKED (paper not readable, SILAC channels and run names not explained)

Dataset: "Monitoring cellular phosphorylation signaling pathways into chromatin and down to the gene level" (PRIDE; HeLa; thiophosphate enrichment with iodoacetyl beads, PS-ChAP). 29 raw files.
Paper: Han et al., Mol Cell Proteomics 2015, doi:10.1074/mcp.M115.053421, PMID 26543102, PMC4813704.

## What is established
- Real Thermo raw files, DDA with orbitrap HCD MS2. Per raw header: 25 runs on a Q Exactive, 4 on an Orbitrap Elite (72_4_MBTO_SILAC, 72_4_MBTO_SILAC_130719153334, DRUG_MBTO_SILAC, Drug_2_SILAC_MBO). PRIDE lists LTQ Orbitrap for all.
- Trypsin; 20 ppm precursor. The six deposited Mascot searches used 0.02 Da for fragments, PRIDE states 0.5 Da.
- Supplement: Tables S1 and S2 are peptide and protein enrichment at pH 8 from HeLa nuclei; S4 is control and alpha-amanitin combined (spectra named DRUG_MBTO_SILAC); S5 is starved and re-fed cells combined (72_4_SILAC_1_MBTS).

## Why blocked
- 16 runs are SILAC mixtures. No readable source gives the light and heavy sample.
- MBO, MBTS, MBTO, 72_4 and the numbers 1_1 to 2_4 are not explained, so conditions and replicates would be guesses.
- Four runs have another pH in the raw header than in the deposited name (pH 4 and pH_3, pH 8 and pH_7).
- The full text could not be read: Europe PMC answered HTTP 500, PMC asked for a captcha, NCBI efetch returns front matter only.

## Needed to unblock
A person reads the Methods and figure legends (free in PMC) and notes the SILAC scheme, the meaning of the run names and the replicates. The instrument and search findings above can then be reused.

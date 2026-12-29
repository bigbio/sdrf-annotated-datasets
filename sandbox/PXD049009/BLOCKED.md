# PXD049009 - BLOCKED: not bottom-up MS proteomics

Reason: not-ms-proteomics
Unblock: nobody (outside SDRF ms-proteomics scope) unless a curator decides native/intact-mass MS of purified recombinant proteins should get an SDRF template; no spec change is made here.

## What was checked
- PRIDE record (https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD049009) and full file list: 23 files, 11 zip archives of Thermo .RAW files or exported .txt spectra, plus 9 .xlsx lists (theoretical intact masses, m/z and charge states, file assignments). No search output, no peptide or protein identification result.
- Publication (Nat Commun, doi 10.1038/s41467-025-61554-y, PMC12420816): in vitro Mpro cleavage of recombinant coronavirus nsp7-11 polyproteins and nsp16 binding, measured by native MS on a Q Exactive UHMR. Analysis is UniDec deconvolution and a custom Python script for kinetics; there is no digestion, no enzyme-cleaved peptides, no database search, no modifications searched.
- Samples are purified recombinant proteins (expressed in E. coli, SARS-CoV-1/2, MERS-CoV, HCoV-229E constructs), time points and replicate injections, not biological samples with tissue, cell line or disease. Cleavage agent, search tolerances and modification parameters required by ms-proteomics do not exist for this deposit.
- Archive structured fields list Q-Tof Ultima and Q Exactive; the paper states Q Exactive UHMR Orbitrap only (not used).
- Not already in datasets/ or sandbox/ of the target repository.
- Two RAW archives (continuous_nsp711N_raw.zip, nsp711C_continuous_raw.zip) are single multi-hundred-MB RAW files that are not valid standalone zips (truncated/large-zip); not needed for the decision.

# PXD027160: BLOCKED

Reason: no public source says which of the 12 raw files (Sample_1 to Sample_12) is the GFP control, the UBXD9-GFP or the GFP-UBXD9 co-immunoprecipitation, or which biological replicate it is.
Unblock: the submitter provides a table of raw file name, bait (GFP, UBXD9-GFP, GFP-UBXD9) and biological replicate (for example the MaxQuant experimental design or Perseus grouping).

## What is established
- Organism Dictyostelium discoideum AX2; GFP-trap co-immunoprecipitation with three strains: GFP (negative control), UBXD9-GFP, GFP-UBXD9.
- Four independent biological replicates (Riehl et al. 2021, doi:10.3389/fcell.2021.748860, PMC8495200). Three strains times four replicates matches 12 files, but not the assignment.

## What was checked
- PRIDE record and file list: 12 raw files only; no search output, experimental design or SDRF. https://www.ebi.ac.uk/pride/archive/projects/PXD027160
- Article full text and its supplementary PDF (Data_Sheet_1.PDF): protein-level comparisons only, no file or sample identifiers.
- Raw file headers (all 12): instrument method 60min_IP, autosampler vials D1 to D12 of a 96-well plate; no sample name or comment naming the bait was found. Vial order differs from file number order and does not show groups.

## Other observations for a later annotation
- PRIDE lists the instrument as Q Exactive HF; the raw headers and the article say Q Exactive Plus.
- The related BioID deposit PXD027162 also lists files named ..._Eichinger_Sample_11.raw and ..._Sample_12.raw from the same 2018 acquisition series. File contents were not compared. The submitter should confirm which experiment they belong to.
- Intensity-based assignment from the raw spectra was not attempted.

# PXD018444: BLOCKED

Reason: the deposit mixes three separately analysed sub-experiments (A, B, C), and the sample identity and replicate structure cannot be confirmed without the paper. The raw files are only deposited inside .rar archives, so the file list cannot be verified against the design files.

## What was checked
- PRIDE record: https://www.ebi.ac.uk/pride/archive/projects/PXD018444. It describes a method comparison (Tecan Resolvex A200 peptide clean-up vs manual Sep-Pak) on trypsin-digested CHO-K1 cell lysate. Q Exactive Plus, MaxQuant 1.6.10.43, label-free, no match between runs, and the three set-ups were analysed separately.
- Deposited design files ExperimentalDesignTemplate_A/B/C_withDescription.txt (read in full). They give one description per raw file: workflow, sorbent, starting amount, "Purification Replicate" and "Measurement Replicate".
- Files: Raw_A/B/C.rar (13.3, 7.1 and 3.8 GB), SEARCH_*.rar, andromeda_*.rar, proteinGroups_A/B/C.txt. The raw files are inside the .rar archives and were not listed.
- Paper (Schelletter et al., Rapid Commun Mass Spectrom 2021, PMID 32583429, doi:10.1002/rcm.8873): Europe PMC has no open full text, so only the abstract was read. A Europe PMC search for the accession found no other paper.

## Open points that block the mapping
1. Set C contains `TT2-M/W-dd-*` runs (filter-aided digest) and set A an "alternative sample, partially digested". The abstract mentions a time-resolved biological application, and the keywords mention fed-batch cultivation. What these samples are is not stated.
2. Whether "Purification Replicate" means separate preparations of one lysate (technical) or separate lysates (biological) is not stated in the public record. This decides how many `source name` values there are.
3. Several runs are marked "data not used" (Trace, Test 1/2, TT2 300 ug) with no sample description.
4. The three set-ups were searched separately, so they need separate SDRF files. Each file's raw names would come from the design txt, not from a verified archive listing.

## What would unblock it
The paper's Methods and Table 1 (sample identity per set-up, lysate and replicate structure), plus a listing of the .rar contents. Licensed access to the paper would be enough for the first part.

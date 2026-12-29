# PXD003104 annotation blocked

PXD003104 (P. falciparum arginine methylation; stage-specific anti-MMA/DMA IP) has a 12-run RAW-to-MSF map but no replicate relationship for the two acquisition sets.

- Each of 12 deposited `.msf` databases matches exactly one RAW file.
- Stage and antibody target decode from filenames and the PRIDE sample-processing protocol.
- Six `anti_` runs have MSF file times in November 2014; six `_april` runs in April 2015. The databases do not state whether those sets are biological replicates, technical repeats, or independent preparations.
- An earlier six-run SDRF draft failed independent review twice for omitting the `_april` set and asserting replicate numbers.

**Evidence checked:** PRIDE project/files JSON; 12 MSF FileInfos tables; campaign note at https://github.com/thanadol-git/NordicSDRF/blob/codex/india-lowest-20/results/india/sandbox/PXD003104/README.md

**To unblock:** a statement of how the November 2014 `anti_` set relates to the April 2015 `_april` set (biological vs technical vs independent).

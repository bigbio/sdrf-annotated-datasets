# PXD016209: N-terminal acetylation by NatB in Arabidopsis thaliana

Reason: replicates-unknown; contradicting-evidence (raw-header sample names disagree with the Naa25 file names).
Unblock: the submitter states what sets 1 and 2 of each genotype are (biological or other replicates) and confirms the genotype of the Naa25-1 and Naa25-2 files.

## Checked
- PRIDE record and all 306 files (102 .raw, 102 .mgf, 102 .dat). Not found under datasets/ or sandbox/ of the target repository.
- Article: Huber et al., Plant Physiology, doi:10.1104/pp.19.00792 (PMID 31744933, PMC6997699). The N-terminome compares wild type (Col-0), naa20-1 (SALK_027687) and naa25-1 (GK-819A05) soluble leaf proteins; no replicate number is given for it.
- Not readable: publisher supplement (HTTP 403), HAL accepted manuscript (bot protection).
- Raw headers (subset): Naa25-1 runs carry the sample name "At-Naa20-1, ..."; Naa25-2 runs carry "NAA30-2, ...". The search headers of the same runs keep them under "Delta Naa25 / Rep-1" and "Delta NAA25-2" folders.

## File layout (clear from the names)
- Six sets: WT-1, WT-2, Naa20-1, Naa20-2, Naa25-1, Naa25-2.
- Each has single SCX fractions 02-11 and pooled fractions 02-05, 06-08, 09-11, each pool run twice (Ch1: method name with "ch-1"; Ch2: all charge states).
- Naa25-1 has extra "-2" runs of several pools; Naa20-2 has an extra Frac02b.

## Technical values for a later annotation
- Instrument in the raw headers: LTQ Orbitrap Velos (PRIDE lists LTQ Orbitrap).
- Method names say CID ("Top20CID"); the PRIDE protocol says HCD. Not checked in scan filters.
- Search headers: 20 ppm precursor, 0.5 Da fragment, semi-trypsin (label differs: "semiTrypsin" in WT-1, "Semi-Trypsin/P" elsewhere checked); fixed Carbamidomethyl (C) and Acetyl:2H(3) (K), variable Oxidation (M), plus the quantitation method for N-terminal acetylation. The PRIDE text says 10 ppm, 0.7 and Trypsin/P.

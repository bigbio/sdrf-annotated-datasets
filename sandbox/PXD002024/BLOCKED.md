# PXD002024: BLOCKED

## Reason
The relationship between the 30 runs (fractions, repeat injections, separate preparations) cannot be established, so `comment[fraction identifier]`, technical replicate numbers and the grouping into source names would have to be invented.

- All runs come from one strain under one condition, so sample characteristics are not the problem.
- 13 runs name a gel mass slice (Mann: 10 slice labels; Ishihama: 55, 70, 100 kDa). Nothing documents what Mann and Ishihama denote, or whether the two runs at 55/70/100 kDa are re-injections or separate preparations.
- The other 17 runs (MP1-3, MP2, MP3, MP_xl, Mp_level1/2, MP_130318, MP-L1 x2, MP-L2 x3 incl. L2-05 and L2-5, MP-L3, Oliver Level1/2 and their blk runs) have no documented preparation: gel-free or gel-based, elution step, fraction or replicate. Suffixes and dates do not establish this.
- The paper's counts (26 injections; 10 gel-free, 16 gel-based) do not match the names. 30 minus the 4 Oliver runs is 26, but 13 slice-named plus 13 others is not 16 plus 10.
- Biological replication (number of cultures or extracts) is not stated.

## What would unblock it
A per-file design sheet from the authors (S.-H. Wu or M.-C. Lai groups) giving, for each raw file: gel-free or gel-based, gel slice or elution step, which runs are repeat injections of the same preparation, the culture or extract used, and whether the 11 LTQ Orbitrap XL runs (including the two `blk` runs) belong to the published study.

A curator could instead decide to accept one source name with technical replicates numbered arbitrarily. That is a policy choice and was not taken here.

## Sources tried
PRIDE record and file list, paper full text, supplementary PDF and five XLS tables, deposited MaxQuant archive (including experimentalDesignTemplate.txt, empty), headers of all 30 raw files.

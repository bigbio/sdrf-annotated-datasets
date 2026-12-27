# PXD024002: BLOCKED (cell line identity and sample-file mapping not establishable)

## Reason
1. The paper (PMID 34530158, PMC8503670) says PXD024002 is the PK-15 dataset and PXD024003 the IBRS-2 dataset.
   Each cell line was one iTRAQ 8plex experiment (6 channels used: 3 mock + 3 SVV-infected), fractionated into 20 fractions.
2. The deposited files do not support that split:
   - The first 2.5 MB of 8 of 10 raw files of PXD024002 (Rawdata_1,2,3,4,5,6,7,8: P170296_1_1, _1_13, _1_17, _1_20, _1_6, _2_1, _2_13, _2_17) are byte-identical
     to the same-named raw files in PXD024003 (IBRS-2); file sizes match too. The embedded acquisition path and method name are the same.
     Rawdata_9 and Rawdata_10 could not be compared (proxy connection resets).
   - The Mascot search file in PXD024002 (dat.tar.gz) has DB=I-qndWL003. The PXD024003 checksum.txt paths name that
     project "I-qndWL003-IBRS2", while the PXD024002 checksum.txt names "I-LQNEp004-PK15". The search result therefore matches
     the IBRS-2 project, not the PK-15 one.
   - PXD024003's dat/mgf archives carry the same member names as PXD024002's.
   - PXD024002 Rawdata_3.tar.gz is 121 MB against 2.36 GB for the same file in PXD024003, so it is truncated.
   So the deposit looks like a copy of the IBRS-2 data, or the two accessions were mixed up; which cell line these runs came from cannot be settled from public evidence.
3. The listing is 10 tar.gz archives, each holding one raw file (P170296_1_{1,6,13,17,20}, P170296_2_{1,6,13,17,20}), not 2 x 20 fractions.
   Only 5 of 20 fractions per plex are present, and nothing maps the plexes _1 and _2 to samples or replicates.
4. The channel map conflicts: the paper Methods say mock = iTRAQ 116/119/121 and SVV = 113/114/115;
   the PRIDE sample protocol says mock = 113/114/115 and SVV = 116/119/121. No supplement table (S1-S5) or deposited design file was readable to settle it.
5. The deposited raw files are .tar.gz archives; mgf_1.tar.gz holds 2 merged peak lists (P170296_1_all.mgf, P170296_2_all.mgf; File269-288 and File291-310)
   and dat.tar.gz one Mascot result (F16FTSNWKF3741_rep1.dat).

## What would unblock it
- Confirmation from the submitters or PRIDE which cell line and which plex each raw file belongs to, and a corrected or complete deposit for PXD024002.
- Supplemental Tables S1-S5 (or a sample sheet) giving the run-to-channel-to-sample map, and the iTRAQ channel assignment for mock and SVV.
- Complete Rawdata_3 archive.

## Values that are settled (for a later annotation)
Organism Sus scrofa (NEWT 9825); cells infected with SVV (MOI 0.5, 6 hpi) vs mock; trypsin; iTRAQ 8plex; Q Exactive (raw header "Q Exactive - Orbitrap MS"; PRIDE lists Q Exactive HF);
MS 70,000, 350-1600 m/z; MS2 17,500, HCD, NCE 30, top 20; Mascot: 20 ppm, 0.05 Da, fixed carbamidomethyl C, iTRAQ8plex N-term and K, variable oxidation M and iTRAQ8plex Y.

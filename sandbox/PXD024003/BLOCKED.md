# PXD024003: BLOCKED

Reason: duplicate deposit, and the run-to-cell-line and channel-to-condition maps cannot be established.

1. Duplicate deposit. PXD024003 (IBRS-2) and PXD024002 (PK-15) hold the same 10 Rawdata tarballs.
   Sampled members match in name, size and content: P170296_1_1/_17/_20.raw and P170296_2_1/_17.raw.
   The first 2-3 MB of each compared tarball is byte-identical.
   mgf_1.tar.gz is identical in both (same SHA-1 for P170296_1_all.mgf and P170296_2_all.mgf).
   Only dat.tar.gz differs. Each holds one Mascot result file: PXD024002 searched P170296_1 (File269.., 336,652 spectra) and PXD024003 searched P170296_2 (File291.., 320,869 spectra).
   Both deposits contain both iTRAQ runs (P170296_1_* and P170296_2_*, 20 fractions each, 40 raw files), so the raw set alone does not separate the two cell lines.
   The Mascot headers of both dat files name the same database, I-qndWL003, which is the IBRS-2 project ID.
2. Cell line per run is not established. Deposited files carry no sample names, only P170296_<run>_<fraction>.raw.
   The checksum.txt paths (PK15 vs IBRS2) are submitter-side folder names, not a documented mapping.
3. Channel map contradicts itself. The PRIDE protocol says mock = 113/114/115 and SVV = 116/119/121.
   The paper's Methods say PK-15 mock = 116/119/121 and SVV = 113/114/115, and also says mock = 113 and SVV = 116 for both cell lines.
   Reporter-ion intensities in the deposited MGF files do not settle which group is infected.
   Run 1 shows some proteins high in 113-115, but run 2 shows only weak, noisy differences.
   Inventing a channel identity is not allowed.
4. Replicate structure: the paper says 3 mock and 3 SVV samples per cell line, one 6-plex per cell line.
   There are 8 iTRAQ channels in the Mascot method, but only 6 are used (113, 114, 115, 116, 119, 121).

What would unblock it:
- Written confirmation from the submitters (Zhang/Chen/Zheng, Lanzhou Veterinary Research Institute) of which run (P170296_1 or _2) is IBRS-2 and which is PK-15, and of which iTRAQ channels are mock and which SVV for each.
- Or a corrected PXD024002/PXD024003 deposit with sample-to-file mapping.
- Then one SDRF should cover both cell lines (40 raw files), not two near-duplicate SDRFs.

Facts established (for a later annotator):
- Organism: Sus scrofa; cell lines IBRS-2 and PK-15; SVV MOI 0.5 for 6 h; iTRAQ 6 of 8 channels.
- Instrument per the paper and protocol: Q Exactive (the PRIDE field says Q Exactive HF). 20 SCX fractions.
- Digestion: trypsin. Mascot search: 20 ppm precursor, 0.05 Da fragment; fixed Carbamidomethyl (C), iTRAQ8plex (N-term), iTRAQ8plex (K); variable Oxidation (M), iTRAQ8plex (Y).
- Raw files appear as 10 tar.gz archives per accession; each has 4 raw files (P170296_<run>_<n>.raw).
- Public evidence: PMID 34530158 (PMC8503670), PXD024003, PXD024002.

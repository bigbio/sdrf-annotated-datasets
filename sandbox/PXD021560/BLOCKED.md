# PXD021560 annotation blocked

PXD021560 (Trypanosoma brucei rhodesiense EATRO-232 suramin-responsive vs EATRO-734 suramin-resistant parasites from infected rats, Mutuku et al., Int J Parasitol Drugs Drug Resist 2021, PMID 33588295, PMC7895675, doi 10.1016/j.ijpddr.2021.02.001; the paper cites PXD021560) is a single TMT10plex pool. One deposited raw file (`Rono_TMT_6plex.raw`, 1.8 GB) carries 6 labelled channels: 3 biological replicates (rats) x 2 isolates.

The channel -> sample map is not available:
- **Paper:** Methods 2.7 name the six channels used (TMT10-126, 127C, 128C, 129C, 130N, 131) and say there were 3 independent replicates per isolate, but never state which channel is which isolate or replicate. No supplementary channel table was found; section 2.8/2.9 and the data statement add nothing.
- **PRIDE FTP folder:** `README.txt` is only a file/mapping list. `proteinGroups_Mutuku.mzTab` is a MaxQuant proteinGroups table with generic `Reporter intensity 1..10` columns and no sample names. `WPSettings.dat` is a 12-byte stub, and the `.apl`/`.mgf` files are peak lists. No mqpar.xml, sample sheet or PD study file is deposited.
- **Reporter intensities:** they are non-zero in more than six of the ten MaxQuant channels (including channels not in the stated 6-channel set), so they cannot be used to infer which channels carry which isolate.

Search parameters are recoverable from Methods (MaxQuant 1.6.0.1, trypsin, carbamidomethyl C and TMT10plex K/N-term fixed, N-term acetyl and Met oxidation variable, Q Exactive, DDA/HCD; the PX record says Q Exactive HF), but with no channel identities no SDRF is emitted.

**Evidence checked:** PX record (ProteomeCentral PROXI), PRIDE FTP listing, `README.txt`, `proteinGroups_Mutuku.mzTab` (header and first rows), Europe PMC record, PMC7895675 full text (Methods 2.1-2.9).

**To unblock:** the TMT channel layout (which of 126/127C/128C/129C/130N/131 is EATRO-232 vs EATRO-734 and rat replicate 1-3), from the authors (submitter Martin Rono, KEMRI) or a deposited study design / MaxQuant parameter file.

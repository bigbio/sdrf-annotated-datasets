# PXD004057 BLOCKED: TMT 6-plex channel-to-sample map not establishable

## Reason
The 18 raw files (1.raw to 18.raw) are TMT 6-plex runs (Mascot search 5140TQ: TMT6plex N-term and K fixed, channels 126-131, one merged search file, so very likely 18 fractions of one plex).
Only a fragment of the design is deposited: the Mascot quantitation block defines one ratio "192positive/192negative" = channel 129 / channel 128.
No source says what "positive" and "negative" mean (for example phage-infected vs not, or lysogen vs cured). No source gives the sample behind channels 126, 127, 130 and 131, and none gives replicate structure.
The SDRF rules forbid inventing channel identities, conditions or replicates, so no SDRF was built.

## Sources exhausted
- PRIDE record: title "Bacillus cereus", terse protocol ("TMT labeling and HPLC fractionation"), no publication in `references`. The structured fields (B cell, acute leukemia, oleate-grown cell) contradict the organism and are wrong.
- Europe PMC and PubMed searches by accession, strain, title keywords and submitter: no paper citing PXD004057 (the same group published only the genome of phage vB_BceS-MY192, PMID 27103733, which has no proteomics).
- Deposited files: Mascot .dat header (search parameters and ratio definition), mgf, PRIDE mzTab (no channel or sample info), mzData-style XML header (sample "Bacillus cereus 192").
- Raw headers: sample labels b1..d2 per file, a tray position, not a biological label. Method iTRAQ_42min_TOP20_30s.meth, instrument "Q Exactive Plus - Orbitrap MS" (contradicts PRIDE "LTQ Orbitrap").
- README.txt on the FTP is empty. No supplement, code or figshare repository is linked.
- Not MassIVE-hosted.

## What would unblock it
The channel-to-sample table for 126-131 (and replicate structure) from the submitter or from the paper that reports "1623 protein groups ... 1609 quantified" in B. cereus 192. A statement of what 192positive and 192negative are would also be needed.

## Facts for a later annotation (all from the deposit)
- Organism: Bacillus cereus (strain 192), taxon 1396 (the mzTab says 45693, a PRIDE inconsistency).
- Digest: trypsin, Trypsin/P, up to 2 missed cleavages (Mascot, DB Merge_uni_B_cereus).
- Fixed: Carbamidomethyl C, TMT6plex N-term and K. Variable: Oxidation M.
- Precursor tolerance 10 ppm, fragment tolerance 0.02 Da.
- Raw headers: Thermo EASY-nLC, Q Exactive Plus, 42 min gradient, top-20 method.

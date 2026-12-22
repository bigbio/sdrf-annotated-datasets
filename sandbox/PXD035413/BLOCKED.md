# PXD035413 annotation blocked

PXD035413 (S. pombe SPK1820, "Mechanistic insights into RNA surveillance by the canonical poly(A) polymerase Pla1 of the MTREC complex", submitter F. Stein EMBL, lab head T. Fischer ANU) is one Thermo `.raw` file (`Lara_200924_P1314_PH_SK_adjusted_R1.raw`, 2,750,574,136 B) run as a single TMT10plex set. The deposited IsobarQuant-style `proteins.txt` has reporter columns 126, 127L, 127H, 128L, 128H, 129L, 129H, 130L, 130H, 131L, but no sample names.

The channel to sample map is not available from any evidence I could read:
- **`metadata_reanalysis.csv`:** the likely map (PRIDE record: 1677 B, sha1 1d3ce21ef68f76f8d82d54882f98bc723821a5c5). It could not be read here: the browser starts a download instead of showing the text, WebFetch is blocked by robots.txt, the PRIDE `downloadFile` URL returned an empty page, and the Google viewer and a text proxy failed. No copy could be compared with the PRIDE size/checksum.
- **Deposited results:** `summary.txt` (Mascot/pyMSsafe, 1 raw) and the `proteins.txt` header carry only reporter ion names. `peptides.txt` and `F100543.dat` were not read for sample names (they are search outputs).
- **Paper (PMC9922296, Soni et al., Nat Commun 2023, doi 10.1038/s41467-023-36402-6):** same title as the PX record, but its Data availability lists GEO GSE206106, BMRB, PDB and SASBDB, with no PXD or PRIDE accession found, and the PX record still says "publication pending". Methods say only "three biological replicates ... control, wild-type and mutant derived lysates (n = 3)" (9 samples for 10 channels) and give no channel table. The paper names an Orbitrap Fusion Lumos while PX says Q Exactive; the `.raw` header was not read.
- **Not checked:** the paper's Source Data xlsx.

Search parameters from the paper (Mascot, carbamidomethyl C fixed, TMT10plex K fixed, 10 ppm / 0.02 Da) are recoverable, but with no channel identities no SDRF is emitted.

**Evidence checked:** ProteomeXchange PROXI record, PRIDE v3 `files/all` (6 files, all PXD035413), FTP listing, `summary.txt`, `proteins.txt` (first 44 k characters), Europe PMC/PMC full text of PMC9922296.

**To unblock:** the contents of `metadata_reanalysis.csv` (read as text and checked against the 1677 B / sha1 above), or the authors' channel layout; confirmation that this deposit belongs to PMC9922296.

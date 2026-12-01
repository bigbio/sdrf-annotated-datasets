# PXD079661 — acquisition method needed

The accession-bound [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD079661) has 90 RAW files. Their filenames encode three brain regions (`Cerebellum`, `Cortex`, `Hip`) and four condition labels (`CTL`, `HS`, `Treatment`, `HS-Treatment`). For each region there are 7 CTL, 8 HS, 7 Treatment, and 8 HS-Treatment files, with the same numbered groups across regions. The [published article](https://link.springer.com/article/10.1007/s00210-026-05686-y) describes control, heat stress, edaravone, and combined treatment in male Wistar rats, but its accessible preview does not state DDA or DIA.

One deposited RAW archive was inspected by byte range; see `annotations/evidence/PXD079661/raw_method_inspection.md`. It confirms Bruker nanoElute/OTOF modules and `Mode_ScanMode=4` for the main acquisition segment. No authoritative mapping of that numeric mode to the SDRF acquisition category was found, and one inspected run cannot establish all-run consistency. The accession's instrument field says `Bruker software`, which is not an instrument model.

Needed to approve an SDRF: the acquisition category and instrument model for the 90 runs, confirmed by a method description or readable vendor metadata. No SDRF is approved for this accession.

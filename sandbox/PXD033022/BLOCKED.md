# PXD033022 — lens region code key missing

The complete paginated PRIDE manifest has 218 files, including 52 primary `.wiff` runs and 52 `.wiff.scan` companions. Raw names encode short codes such as C7, E8H, F5 and G7H, gel-band extraction, dilution and reinjection. The methods describe several pooled bovine lens regions and untreated versus isotope-labelled glucose cultures, but do not provide a deposited key connecting each code to lens region, treatment or pool.

The run names alone cannot support biological factor assignments. Required next evidence: a sample/gel key mapping the C/E/F/G and numeric/H codes to lens regions, culture treatment and pooled material. This note uses all three PRIDE file-list pages; the API caps a page at 100 even when a larger page size is requested.

Sources: [PRIDE project](https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD033022), [PRIDE file list](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD033022/files?page=0&pageSize=100).

## Additional evidence (NordicSDRF review, 2026-12-03)

- Paper: Zahraei et al., Front Physiol 2022, PMID 35711316, PMC9194507, DOI 10.3389/fphys.2022.901407; its Data Availability names PXD033022. The Methods name the micro-dissected lens regions (central/peripheral/equatorial epithelium, peripheral fibres, central nucleus; n = 6 lenses) and run pellet and supernatant on SDS-PAGE, but give no run table. The Fig. 4 legend defines only CE, PE, EE and PF. No file code appears in the paper.
- The only paper supplement, `DataSheet1.docx`, was not checked for a key; it is the most likely place for one.
- ProteinPilot `PeptideSummary`/`.group` files could not be opened (FTP and PRIDE file viewer timed out), but they would repeat the opaque codes rather than decode them.
- Instrument conflict: PX/PRIDE record says TripleTOF 5600, the protocol text says 6600.
- Search settings are recoverable from the protocol (trypsin, iodoacetamide, ProteinPilot Thorough ID); only the code -> region/pellet-supernatant/lens key is missing. A coarse fallback SDRF (organism part = lens, region `not available`) would validate but say almost nothing.

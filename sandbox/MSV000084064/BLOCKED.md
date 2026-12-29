# MSV000084064: Addition of insoluble fiber to isolation media allows for increased diversity of lab-cultivable microbes derived from gut samples IDBAC FILES

Reason: MSV000084064 deposits no vendor raw or acquisition files, so comment[data file] cannot be filled and no SDRF can be built. The raw/ folder holds only two IDBac SQLite databases (All_Zfish_Data.sqlite, 484442112 bytes; Plate2_ZFish_Specific.sqlite, 155869184 bytes) with converted MALDI-TOF spectra and peak matrices; ccms_parameters/params.xml is the only other file listed. The databases record the original Bruker flex acquisition paths, but those files are not among the deposited files.

Unblock: 
- The depositor adds the Bruker flex raw acquisition folders for each spot to MassIVE (or names a public deposit that holds them).
- A table mapping each acquisition folder to isolate, isolation medium, acquisition mode and spot replicate (the SQLite databases and supplementary tables may supply part of this).

## Checked

- `ftp://massive-ftp.ucsd.edu/v02/MSV000084064/` — Listed over FTPS: folders ccms_parameters and raw; raw holds two .sqlite files; ccms_peak, peak and other folders not found.
- `https://datasetcache.gnps2.org/datasette/database/filename.json?dataset=MSV000084064` — Three files: params.xml and the two .sqlite files.
- `https://massive.ucsd.edu/ProteoSAFe/QueryMSV?id=MSV000084064` — Page retrieved; repository record also read from the prefetched ProXI JSON (instrument autoflex, no associated publication listed).
- `ftp://massive-ftp.ucsd.edu/v02/MSV000084064/ccms_parameters/params.xml` — Upload mapping names only the two .sqlite files.
- `ftp://massive-ftp.ucsd.edu/v02/MSV000084064/raw/All_Zfish_Data.sqlite` — Downloaded and queried: tables metaData, XML, massTable, IndividualSpectra, version.
- `ftp://massive-ftp.ucsd.edu/v02/MSV000084064/raw/Plate2_ZFish_Specific.sqlite` — Downloaded and queried: same tables plus locale.
- `https://pmc.ncbi.nlm.nih.gov/articles/PMC7524352/` — Full text read through a page-fetch agent: no Data Availability statement, no repository accession or external data link.
- `https://pmc.ncbi.nlm.nih.gov/articles/instance/7524352/bin/KGMI_A_1740073_SM8795.pdf` — Unavailable: download interstitial page instead of the PDF. Europe PMC returned 403 for the same file and reports the article as not open access.
- `https://www.biorxiv.org/content/10.1101/854109v1.full` — Unavailable: HTTP 429 rate limit.

## Notes for a later annotation

- The spectra mix protein-range and small-molecule-range acquisitions of bacterial isolates and controls (Autoflex Speed, per the publication), so only part of the deposit is protein MS.
- All_Zfish_Data.sqlite: 626 spectrum records, 85 metadata entries (80 isolate codes plus Fiber, ISP2, Matrix, Pep, Protein by their names); 305 records have maxMass above 5000 Da and 321 do not. The deposit description says 82 isolates.
- Plate2_ZFish_Specific.sqlite: 210 spectrum records, 38 metadata entries, all acquired 2019-01-18. Overlap with the larger database was not tested.
- Taxonomy fields in the inspected metadata rows of Plate2_ZFish_Specific.sqlite are 'None'. Supplementary tables of the publication could not be read.

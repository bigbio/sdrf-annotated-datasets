# PXD010232 annotation blocked

PXD010232 (Lim et al., Electrophoresis 2018, PMID 30280388, DOI 10.1002/elps.201800258: hypolipidemic effects of Tamarindus indica fruit pulp extract in normal and diet-induced hypercholesterolemic hamsters, serum 2-DE) deposits five excised 2-DE protein spots, not per-animal or per-group runs: `Spot14`, `Spot23`, `Spot31`, `Spot55`, `Spot102` (each a `.zip` of MALDI-TOF/TOF peak data plus a Mascot `.dat`), and `OTHER.zip`. Instrument 4800 Proteomics Analyzer (PX record); Mascot header says MALDI-TOF-TOF, trypsin, carbamidomethyl fixed, oxidation variable, 100 ppm / 0.3 Da, SwissProt (Spot14.dat read).

No defensible run to sample mapping exists:
- A spot is a protein feature picked from a gel, not a sample. Which hamster group (control / Tifpe / high-cholesterol diet / diet + Tifpe), gel or animal each spot was cut from is stated nowhere in the PX record, README.txt (file table only) or the `.dat` header (only a spot label, e.g. "O17" for Spot14, and an internal Spot Id).
- The paper is not open access and not in PMC (Europe PMC: inPMC N, isOpenAccess N), so Methods and any spot table were not readable.
- Raw files are zipped; nothing was extracted. `OTHER.zip` (2 MB) was not opened (no network in shell, zip not viewable in the browser).

**Evidence checked:** ProteomeCentral PROXI record; PRIDE FTP directory listing and README.txt; Spot14.dat header; Europe PMC record.

**To unblock:** the paper's Methods/supplementary table linking spot numbers to hamster group and gel (from the authors or the full text), and the content of OTHER.zip.

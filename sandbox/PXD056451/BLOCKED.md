# PXD056451 — BLOCKED

`PXD056451` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD056451)) is held in `sandbox/PXD056451/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

12 of 20 deposited Thermo RAW files (60% of the deposit: PAP23_075-082 and PAP23_087-090) lack any public sample-to-file mapping, biological/technical replicate structure, fraction status, or organism/blank provenance. The authors' R Markdown analysis script (PMC12306008 Additional file 3, 12915_2025_2334_MOESM3_ESM.html) explicitly reads an external file named 'sample_assignment.txt' to map all 20 MaxQuant proteinGroups.txt LFQ columns before subsetting exclusively to the 8 published cultures (BttCry- 1..4 = C-1..C-4 = PAP23_071-074; Btt 2023-1..4 = P-1..P-4 = PAP23_083-086, confirmed via exact log2 LFQ match against Additional file 2 Table S6). 'sample_assignment.txt' is absent from the jPOST FTP directory (JPST003396), JPST003396_all.zip, PMC12306008 Additional files 1-3, all 20 RAW file headers/trailers, mzTab.mzTab, and all related publications/repositories. Empirical proteinGroups.txt profiling further shows the 12 unmapped runs are heterogeneous (PAP23_087-090 are 96.6-98.1% trypsin/keratin contaminants consistent with possible blank/medium controls; PAP23_079-082 show elevated non-BTT B. thuringiensis hits; PAP23_075-078 range from 65 to 531 bacterial MS/MS protein groups). Under SDRF-Proteomics v2.0.0 (ms-proteomics@2.0.0) and bigbio/sdrf-annotated-datasets rules, all 20 deposited RAW files must be retained, yet the 12 unresolved runs cannot be validly represented without fabricating required values: (1) assigning 12 distinct placeholder source names while omitting characteristics[biological replicate] falsely declares 12 distinct biological samples under SDRF v2.0.0 §9.2 (and fails adversarial review Finding 1 and the zero-fabrication gate), while collapsing them into one source name falsely asserts a single biological unit and requires fabricating technical replicate or fraction numbers; (2) comment[fraction identifier] is a required integer (allow_not_available=false) with no primary evidence supporting unfractionated status (1) for the 12 unmapped runs; (3) characteristics[organism] is required with allow_not_available=false, and attributing Bacillus thuringiensis to all 12 runs fails adversarial review Finding 2 given 96.6-98.1% contaminant signal in PAP23_087-090 and shared-database search confounding; and (4) characteristics[organism part] cannot take 'not available' under sdrf-tools rules and cannot be verified as 'not applicable' for unidentified specimens. This dataset is a candidate for sandbox/ pending depositor confirmation of sample_assignment.txt (or equivalent plate/sample map for wells C10-D5 and D10-e1).

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD056451&outputMode=XML
- https://repository.jpostdb.org/entry/JPST003396
- ftp://ftp.jpostdb.org/JPST003396/ (full directory listing of all 33 entries; sample_assignment.txt absent)
- ftp://ftp.jpostdb.org/JPST003396/JPST003396_all.zip (ZIP64 central directory verified: 32 entries matching FTP directory, no sample_assignment.txt)
- ftp://ftp.jpostdb.org/JPST003396/parameters.txt (MaxQuant 2.1.3.0; 6 FASTA databases covering BTT.faa, Bt407 UP000010109, Bt tolworthi UP000055316, Bacillus phage Bam35c UP000002550, Bt IS5056 TaxID 1286404, B. cereus TaxID 1396)
- ftp://ftp.jpostdb.org/JPST003396/summary.txt (20 experiments numbered 71-90; no sample names)
- ftp://ftp.jpostdb.org/JPST003396/proteinGroups.txt (LFQ columns 71-74 and 83-86 match Table S6 C-1..C-4 and P-1..P-4; columns 75-82 and 87-90 unmapped; 87-90 are 96.6-98.1% contaminant intensity)
- ftp://ftp.jpostdb.org/JPST003396/mzTab.mzTab (all 20 ms_run locations verified; no sample metadata)
- ftp://ftp.jpostdb.org/JPST003396/tables.pdf (standard MaxQuant column documentation PDF; no sample map)
- ftp://ftp.jpostdb.org/JPST003396/230303_C23_015_OE480_Thermo_Rev00_#23_011_PAP23_071.raw through PAP23_090.raw (all 20 Thermo RAW binary headers and representative trailers probed: 96-well plate wells C6-D12 and e1, acquired 2023-06-12 to 2023-06-15, identical method 200414_Standard_480_opt_Thermo_Rev00.meth, no embedded sample names or comments)
- https://doi.org/10.1186/s12915-025-02334-4 / https://pmc.ncbi.nlm.nih.gov/articles/PMC12306008/ (Baur et al. 2025 BMC Biology full text and Data Availability)
- https://pmc-oa-opendata.s3.amazonaws.com/PMC12306008.1/12915_2025_2334_MOESM1_ESM.docx (Additional file 1: Figs S1-S4; no sample map)
- https://pmc-oa-opendata.s3.amazonaws.com/PMC12306008.1/12915_2025_2334_MOESM2_ESM.xlsx (Additional file 2: Meta + Tables S1-S6; Tables S5/S6 cover only C-1..C-4 and P-1..P-4)
- https://pmc-oa-opendata.s3.amazonaws.com/PMC12306008.1/12915_2025_2334_MOESM3_ESM.html (Additional file 3: R Markdown analysis code referencing unavailable sample_assignment.txt and selecting only BttCry- and Btt 2023)
- https://doi.org/10.1101/2024.11.21.624623 (bioRxiv preprint PPR944008)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10618857/ and ftp://ftp.jpostdb.org/JPST002026/ (Länger et al. 2023 Biol Lett; confirmed separate 2021 acquisition PAP21_259-274.raw)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12176410/ (Baur et al. 2025 PLoS Pathogens; confirmed no proteomics)
- Web searches across GitHub, Zenodo, Figshare, OSF, Dryad, and University of Münster repositories for sample_assignment.txt, JKu_23_011, PAP23_071/075, and JPST003396

## Files

- `sandbox/PXD056451/BLOCKED.md` — this note
- `sandbox/PXD056451/PXD056451.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD056451/PXD056451.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD056451/PXD056451.sdrf.tsv` — local draft artifact, preserved for reference only

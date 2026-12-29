# PXD004608 - BLOCKED (no iTRAQ/TMT channel to sample map)

Reason: no accessible source says which mouse, pool or condition each reporter channel carries, for either the iTRAQ 8-plex B-cell set or the TMT 10-plex plasma set.

Unblock: obtain the channel map from the paper's experimental design figure or supplement (doi:10.1074/mcp.M116.063511), from the submitter, or from the first author's doctoral thesis (University of Southampton repository record 434993). Someone with access must give, per channel, the condition (wild type, Emu-myc, Emu-TCL1), the mouse or pool identity and the pool composition.

## Established

- Mus musculus; Emu-myc and Emu-TCL1 B-cell tumour models, with healthy splenocyte B cells and plasma (PRIDE record). PMID 28062796, doi:10.1074/mcp.M116.063511.
- 166 raw files in the deposit: 96 B-cell and 70 plasma. The two deposited PD 1.4 .msf files list 96 and 70 input files.
- B-cell set: iTRAQ 8-plex (113-119, 121). The .msf reports ratios over 113 and over 114; the channel names are the plain reagent masses, with no sample labels.
- Plasma set: TMT 10-plex (126-131). All reported ratios are over 126; the channel names are plain, with no sample labels.
- Denominator choice alone does not establish which channels are controls or references.
- The .msf input list calls the files deposited as "140102_BCells_MycTCL1_Repeat_*" by the names "140102_BCells_MycTCL1_2_*" and "_3_*" (a second acquisition of part of the B-cell set).
- Sample preparation (PRIDE record): MMTS alkylation, trypsin (plasma: additional Lys-C), high-pH C8 fractionation, plasma pools enriched by SuPrE-SEC. Instrument listed as LTQ Orbitrap Elite.
- Search settings in the .msf files (partial reading): trypsin; fragment tolerance 0.02 Da (HCD) and 0.5 Da (CID); static reporter label on peptide N-terminus; variable reporter label (Y), oxidation (M), deamidation (N,Q), phospho (S,T,Y) in the second-stage search.

## Sources

Read: PRIDE project record and file list; Europe PMC abstract; small tables (workflow parameters, input file list) of the two deposited .msf files by HTTP range requests.

Refused or unavailable (not worked around):
- Europe PMC supplementaryFiles: refused, article is not open access. fullTextXML: HTTP 500. PDF and article page: HTTP 403.
- NCBI efetch for PMC5341001: front matter only, publisher does not allow full-text XML. BioC: HTTP 429.
- PMC article page: browser verification (reCAPTCHA) page only.
- Publisher site (mcponline.org): HTTP 403.
- Thesis record https://eprints.soton.ac.uk/434993/ : HTTP 401 (title and abstract seen only in a web search result).
- University of Manchester research portal record: HTTP 403.

The deposited pep.xml and prot.xml exports were not read; they are search exports and were not expected to name samples.

## Public evidence URLs

- https://www.ebi.ac.uk/pride/archive/projects/PXD004608
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2017/01/PXD004608/
- https://pubmed.ncbi.nlm.nih.gov/28062796/
- https://doi.org/10.1074/mcp.M116.063511

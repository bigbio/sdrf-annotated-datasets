# PXD027593: blocked

**Reason:** No source read says what the R1/R2 suffixes of the run names are (independent exposures or repeat injections), so biological and technical replicates cannot be established. The article's methods could not be read (publisher returned HTTP 403).

**Unblock:** The methods section of doi:10.1039/D2AN00569G (marked open access, CC BY, but not retrievable here), downloaded by a person, or a statement from the submitters of what R1 and R2 are.

## What was checked

- PRIDE record, https://www.ebi.ac.uk/pride/archive/projects/PXD027593 (submissionType PARTIAL; no replicate statement) and its file list: 39 mzXML, 39 msf, 1 FASTA.
- PubMed abstract, PMID 35848500: J774 mitochondrial fractions exposed to pristine (15, 30, 75 nm) and surface-modified (-NH2, -C3COOH, -C11COOH, -PEG) silica nanoparticles at 5 and 15 ug/mL, plus reference SiNP 12 nm and TiO2. No replicate statement.
- https://doi.org/10.1039/D2AN00569G and https://pubs.rsc.org/en/content/articlepdf/2022/an/d2an00569g: HTTP 403.
- https://www.rsc.org/suppdata/d2/an/d2an00569g/d2an00569g1.pdf: HTTP 404.
- Europe PMC: not in PMC; supplementaryFiles returned an error document.
- OpenAlex lists no repository copy. A figshare search by DOI and a University of Ottawa repository search showed no copy.
- Related later paper by the group (PMC11976856): a different, whole-cell experiment; its replicate design does not apply.

## What is already clear from the run names and the abstract

Names read `LH181024_OT_BM<n>-58_<dose>_<particle>_R<k>_NOTAG_NODETERGENT_J774-MOUSE.mzXML`.

- dose: 5 or 15 (the two doses of the abstract, ug/mL)
- particle: CONTROL, P15, P30, P75 (pristine sizes), NH2_15, C3_15, C11_15, PEG_15 (surface modifications), SINP_12, TIO2 (reference particles)
- k: 1 or 2 (meaning not stated)

39 mzXML runs: 10 particle/control groups x 2 doses x 2, except that 15/CONTROL has only R1.

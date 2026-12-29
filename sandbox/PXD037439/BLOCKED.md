# PXD037439: BLOCKED (no SDRF written)

## Reason
The deposit holds MALDI-TOF peptide-mass-fingerprint data for gel spots. The public record does not say which sample each spot was excised from, so the sample-to-file mapping cannot be established.

- The study compares HEK293T cells transfected with Dsup (Dsup+) with empty-vector cells (Dsup-), at basal state and 24 h after UV-C, with three independent cultures per condition.
- File names carry a spot number and BAS or UV. They do not say Dsup+ or Dsup-, nor which culture or gel.
- The Mascot result XML files carry the spot number (COM field) and no genotype, culture or gel identifier.
- The paper says differential spots were excised from MS-compatible silver-stained gels, and mentions identification of the same spot from multiple preparative gels. It does not assign spots to gels.
- Inferring the genotype from the direction of abundance change, or naming one source per spot or per condition, would invent samples or assignments.

## What the record does establish
- Homo sapiens, HEK293T; trypsin; Bruker UltrafleXtreme MALDI-TOF/TOF, positive reflector mode; carbamidomethyl (C) fixed, oxidation (M) variable.
- 130 XML files: 65 flexAnalysis peak lists (peaklist_<spot>_<BAS|UV>.xml) and 65 Mascot 2.8.1 PMF results (FT*.xml). No vendor raw spectra (PRIDE submission type PARTIAL).
- BAS or UV per file name. The paper reports 19 identified basal spots and 46 identified UV-C spots (65 in total).

## Other discrepancy to carry forward
The paper and PRIDE data processing protocol state 20 ppm mass tolerance. The deposited Mascot results record 50 ppm in 63 of 65 files and 20 ppm in 2. A future SDRF should follow the search output, per file.

## What was checked
- PRIDE project record and file list; all 130 deposited XML files (PXD037439).
- Full text: PMC10380570 (PMID 37511223, DOI 10.3390/ijms241411463).
- Supplement ijms-24-11463-s001.zip was NOT read. The MDPI link returned HTTP 403; the PMC link returned a browser-check page, which was not bypassed; Europe PMC supplementaryFiles returned only figure images; a figshare search by DOI returned nothing.
- Duplicate study: no PXD037439 entry under datasets/ or sandbox/ in the local copy of the community repository. The online listing lookup failed (truncated by GitHub).

## What would unblock it
A statement from the authors, or a supplementary table, giving for each spot file the genotype (Dsup+ or Dsup-) and ideally the culture or preparative gel it was excised from, or saying that the gels were made from a defined pool of samples. A user can also download the supplement in a browser and check it for this.

## Sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD037439
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/07/PXD037439/
- https://europepmc.org/articles/PMC10380570
- https://doi.org/10.3390/ijms241411463

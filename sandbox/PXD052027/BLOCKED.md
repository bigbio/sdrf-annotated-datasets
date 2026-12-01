# PXD052027 — treatment-code key needed

The accession-bound [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD052027) lists 12 U87 RAW files with A/B and numeric filename codes. The [published article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11550653/) reports four conditions: DMSO, paclitaxel, topotecan, and the drug combination. The record does not define the run-level code-to-treatment mapping.

The article's Europe PMC [full-text XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11550653/fullTextXML) identifies `mmc1.docx` as a 41,099-byte supplement. The matching [publisher asset](https://ars.els-cdn.com/content/image/1-s2.0-S2405844024154515-mmc1.docx) was obtained and inspected on 2026-12-01; it contains differential-protein tables for the three drug contrasts but no RAW filename or A/B-code key. A BioStudies `S-EPMC11550653/mmc1.docx` file was also returned, but it is 20,364 bytes and contains an unrelated Newcastle–Ottawa scale table, so it was excluded as mismatched evidence.

Needed to approve an SDRF: the mapping from all 12 RAW filenames to the four treatment groups, plus the meaning of A/B and 1–4 replicate codes. No SDRF is approved for this accession.

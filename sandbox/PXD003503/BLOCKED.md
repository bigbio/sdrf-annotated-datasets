# PXD003503

Reason: spec-limitation. All 86 runs are direct-infusion 9.4 T FT-ICR acquisitions of purified histone H2B (33 broadband precursor-only, 53 ECD on selected precursors). The required comment[proteomics data acquisition method] allows no reserved word, and no PRIDE acquisition-method term truthfully describes these runs.

Unblock: a specification or PRIDE ontology change that adds a term (or allows "not applicable") for direct-infusion MS1-only and manually targeted MS/MS runs.

## Detail

- Data are usable: the .dat files are Predator data station acquisition files (header read by range request on two files), not search results.
- The sample map looks recoverable from the file names and the article, so this is not the blocker:
  - BEAS-2B: NT and T (iAs-transformed); 3 broadband files (rep1-3) and 5 ECD files each.
  - HeLa: wt/WT, p5uM and 1uM sodium arsenite at days 4, 8 and 16; 3 broadband files and up to 5 ECD files per condition.
  - The article reports three technical replicates; rep1-3 and the ECD m/z-series files still need checking against it when annotating.
- Article: custom-built 9.4 T FT-ICR, positive ESI, direct infusion at 0.35 uL/min, precursors selected by quadrupole and SWIFT, ECD; no protease (top-down).

## Sources

- https://www.ebi.ac.uk/pride/archive/projects/PXD003503
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4937513/ (PMID 27169413, doi:10.1074/mcp.M116.058412)

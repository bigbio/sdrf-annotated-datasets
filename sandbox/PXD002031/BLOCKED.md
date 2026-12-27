# PXD002031: BLOCKED

## Reason
The TMT channel-to-sample map cannot be established. All 20 raw files are 6-plex TMT runs
(channels 126-131, Libra configuration in the deposited pepXML) forming three sets:
rj16-4 (peritoneal macrophages), mg1-cohort1 and mg1-cohort2 (bone marrow-derived macrophages).
No source that could be read says which channel holds which genotype, stimulation or replicate,
or what the two channels beyond the four conditions of one cell type contain.

## What would unblock it
- The article supplements, downloaded by a person in a browser from the PMC record PMC4475445:
  NIHMS685363-supplement-2.xlsx (phosphopeptide table) and NIHMS685363-supplement-1.pdf.
  It is not known whether they state the channel assignment.
- Failing that, the channel layout of the three 6-plex sets from the submitter or corresponding author
  (including the use of the two extra channels and which mice or preparations each channel holds).

## Sources tried
- PRIDE project record and full file list: no design or sample file.
- Article text (PMC author manuscript PMC4475445) and Figure 1: conditions only, no channel labels.
- Europe PMC fullTextXML: HTTP 500. Europe PMC supplementaryFiles: refused, article is not open access.
- PMC supplement links: return a browser-verification page instead of the file; not circumvented.
- Publisher (doi.org to academic.oup.com): HTTP 403.
- PMC open-data bucket: article XML and text only, no supplementary files.
- figshare and Zenodo searches: no records.
- Deposited pepXML (PM-y, PM-st, BMMO-y1, BMMO-y2 in full; BMMO-st1, BMMO-st2 file heads):
  channel m/z and correction factors, no sample names seen.
- Raw headers (one pY run per set, first 4 MB): method and file paths, no sample names.
- Linked dataset PXD002013: a different experiment (iTRAQ, human cell lines).
- sdrf-tools fetch and channel-evidence: failed on Europe PMC HTTP 500 (retried).
- sdrf-tools curated: failed (truncated GitHub listing). The repository checkout has no PXD002031 in
  datasets/ or sandbox/. No open pull request or competing claim for PXD002031 was found.

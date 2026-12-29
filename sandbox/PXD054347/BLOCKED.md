# PXD054347: BLOCKED

Reason: no-sample-map. No public source read assigns the deposited runs to patients, healthy controls or disease controls (43 white blood cell runs under 20 laboratory sample numbers; 36 vesicle runs named only exo_1-1 to exo_3-16).

Unblock: the submitter provides a per-file table of sample, group (with paper patient number) and replicate or fraction role; the Spectronaut condition setup would cover the white blood cell runs.

Public sources checked:
- PRIDE project record and full file list
- Paper (PMID 39948634, PMC11823195): full text, Tables 1 and 2, supplementary table 1 and supplementary figure 1 (group counts only); supplementary tables 2-4 (result lists)
- Three Q Exactive raw headers (DIA methods, no sample label seen)
- One timsTOF .d.zip SampleInfo.xml (run name only)
- Spectronaut .sne file: sampled by byte ranges only (14.6 GB, too slow to read in full); no run-to-condition table found in the parts read

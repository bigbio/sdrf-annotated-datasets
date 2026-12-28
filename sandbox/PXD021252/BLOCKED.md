# PXD021252: BLOCKED

Reason: no sample-to-file map. Each of the 163 runs is one excised 2D-gel spot, and no source says which gel, treatment or replicate it came from.
Unblock: the submitter provides, per raw file, the source gel (cell line, treatment, replicate) and spot name, and confirms that every run belongs to this study.

## Sources checked
- PRIDE record and file list: 229 RAW entries forming 163 runs (92 Waters, 66 Sciex .wiff pairs, 5 Bruker) and 163 Mascot .dat files, one per run.
- Author manuscript (https://hal.science/hal-03223058): 2D gels for control, copper ion, polyacrylate and copper-polyacrylate (3 each), J774A1 cells. No statement of which gels spots were cut from.
- Supplementary tables 1-9 and gel image figures (Elsevier mmc1-mmc13): no run names in the text of mmc1-mmc9; the one gel image viewed (mmc10) has no spot labels, mmc11-mmc13 were not inspected.
- Headers of all 163 Mascot results: run names, lab codes and search settings only.
- Raw metadata of 8 runs: lab sample codes, plate or vial positions; no gel or treatment.

## Further concerns
- Acquisitions go back to March 2012, which suggests some identifications were reused from earlier gels (an inference, not shown by any source).
- The paper names only TripleTOF 5600; the deposit also has Waters, TripleTOF 6600 and maXis data.

## Schema note
The installed evidence-manifest schema does not accept an empty `claims` list without `artifact`; the manifest is left in the form requested for blocked datasets.

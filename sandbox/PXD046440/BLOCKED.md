# PXD046440 blocked

Reason: replicates-unknown. No source that could be read says whether the _1/_2/_3 suffixes of the IP runs, or Rep1-Rep3 of the fractionation runs, are biological or technical replicates.
Unblock: the submitters (or a curator with access to the Methods of doi:10.1016/j.cell.2024.11.028) state, for the organelle IPs and for the fractionation, what each replicate is (independent cell cultures and pull-downs, or repeat LC-MS injections).

## What was read
- PRIDE project record and protocols: no statement on replicates.
- Full PRIDE file list (447 raw files), parameters.txt and summary.txt: each run is its own MaxQuant experiment; no replicate type.
- Analysis code, doi:10.5281/zenodo.14000085: the notebooks group the _1/_2/_3 suffixes as "replicates" of a sample and the code mentions "triplicates"; no statement that they are biological.
- The organelles.czbiohub.org page script returned no content.

## What could not be read
- bioRxiv full text and PDF (doi:10.1101/2023.12.18.572249): HTTP 429 on repeated attempts, including after a pause.
- Cell article (doi:10.1016/j.cell.2024.11.028): HTTP 403. It is not in Europe PMC full text, so its supplementary tables were not obtained.
- SSRN copy (doi:10.2139/ssrn.5009076): HTTP 403.

## Already established (for whoever resumes)
- 447 raw files = 375 IP runs (125 name groups with suffixes 1-3, batches by numeric prefix) + 72 fractionation runs (Infected/Uninfected x Cytosol/Nuclear/Organelle/Proteome x Rep1-3 x Fraction 1-3). See PXD046440.run-table.tsv (parsed from file names only; not evidence of the design).
- parameters.txt / summary.txt: MaxQuant 2.2.0.0, Trypsin/P, 2 missed cleavages, fixed Carbamidomethyl (C), variable Oxidation (M) and Acetyl (Protein N-term), label free, human plus OC43 FASTA.
- PRIDE: Orbitrap Fusion Lumos, data-dependent acquisition, HEK293 with CRISPR tags, OC43 infection.

## Other points to settle on resuming
- Cell line: the PRIDE protocol says HEK293; HEK293T is indicated by a web search summary of the preprint and by one analysis notebook comparing with HEK293T data. Confirm in the Methods.
- Meaning and dose of the Harsh, arsenite, brefeldin and CAAX_Unsorted conditions.
- Which tag and protein each bait name refers to.

# PXD049315 - BLOCKED

**Project:** Hydrogen-deuterium exchange MS of recombinant human BAX and BCL-w (PRIDE PXD049315).
**Publication:** Newman et al., Cell 2025, https://doi.org/10.1016/j.cell.2025.10.037 (PMID 41274283)
**Organism:** Homo sapiens (purified recombinant proteins). **Acquisition:** data-independent (HDMSE), SYNAPT G2-Si.
**Reason:** no source that was read says which run belongs to which biological replicate, so the replicate structure and the sample (source name) identities cannot be established.

An SDRF draft was built and **failed an independent agent review**. Its biological and technical replicate numbers and source names had been inferred from acquisition dates and run order. The draft is not included here: `source name` and `characteristics[biological replicate]` are required, and any way of filling them would assert which runs share a sample.

## Review findings

- Blocker: biological replicate ids and source names have no source.
- State "BCL-wD + excess BAXO" got four biological replicates in the draft; the legend of Figure 4D-F states two.
- Technical replicate pairing had no source; some inferred pairs span two days or differ in the amount given in the raw header.

## What was checked

- PRIDE record and file list (https://www.ebi.ac.uk/pride/archive/projects/PXD049315): 111 zipped raw runs, peptide identification tables for some undeuterated controls, and a supplementary workbook. No run-to-replicate table was found.
- `Supplemental_data_file.xlsx` (PRIDE): the sheet "Exp. Parameters and Replication" gives the number of replicates per protein state and time point, but names no run and does not say whether they are biological or technical. The other sheets give peptide coverage and deuterium values, without run names.
- Paper text and figure legends (https://pubmed.ncbi.nlm.nih.gov/41274283/): only statements such as "representative of at least four / three / two biological replicates".
- Raw headers: acquisition date, a free-text sample description and, in it, the protein and amount. None states a preparation or replicate.
- File names: protein state, exchange time and a running number. A running number does not establish a biological replicate.
- Europe PMC supplementary files request: refused, as the article is not in the open access subset. The other supplementary files of the article were therefore not all read.

## What the sources do support (for a later attempt)

- File name, raw header and supplement agree on protein state and exchange time for most runs.
- `2_BCLWd_und5` contains BAX, not BCL-w (raw header name and ion list). `4_BAXo_und2` is named as BAX monomer in its raw header.
- Unresolved: the raw header name of `2_BCLWd_10min4` is possibly truncated; the headers of `4_BAXo_10min1` and `1_BCLWm_1min3` disagree with the file names on state and time respectively.

## What would unblock it

A table from the submitters giving, for each raw file, the protein preparation (biological replicate), the technical replicate and the protein state.

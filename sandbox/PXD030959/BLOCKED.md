# PXD030959: BLOCKED

## Reason

No public source maps any of the 64 deposited runs to a condition, time point, bait, control or replicate.
No SDRF was built.

- Run names are sequence numbers only (3395 Sample01-20, 3426 sample01-20, 3725 Sample01-24 with timsTOF plate positions A1-B12).
- The three deposited proteinGroups tables label their columns 01-20, 01-20 and 01-24. No design file, sample sheet or parameter file is deposited.
- Thermo headers read from 3395 Sample01, 05, 13 and 3426 sample01, 09 give the method (InteractionProteomics), plate position and gradient, but no sample description.
- The PRIDE record names four experiment types (total proteome, EasyPhos, TUBE-MS, AP-MS with Castor1 and Sesn2), starvation of Arg or Leu for 0, 1, 3 and 10 h, and quadruplicates. It assigns none of these to run numbers, and refers to the manuscript for protocols.
- The linked paper (PMID 40912912, DOI 10.26508/lsa.202503324, full text PMC12413550) describes only total proteome and phosphoproteome (Q Exactive HF-X, DIA, Spectronaut). It has no AP-MS or TUBE-MS methods.
- Its figure source data (publisher files 5-9) hold RNA-seq, proteome, phosphoproteome and metabolomics tables. The proteome run names seen there (20200103_QX6_MaTa_...) are not in this deposit.

## Observations from the deposited result tables (not enough to annotate)

| set | runs | files | search database in table | pattern |
|---|---|---|---|---|
| 3395 | 20 | Thermo raw, Q Exactive HF | mouse | Castor1 (Gatsl3) intensity about 1e10 in 05-20, about 1e7 in 01-04 |
| 3426 | 20 | Thermo raw, Q Exactive HF | human | Sesn2 intensity about 1e10 or more in 05-20, at most about 3e7 in 01-04 |
| 3725 | 24 | Bruker .d.7z (timsTOF Pro per PRIDE) | human | no bait-like enrichment seen; purpose not established |

This suggests that 3395 and 3426 are affinity purifications with four control runs each. It does not establish the control type, the order of the conditions, the stimulation in 3426, or the replicate numbering.

The PRIDE record lists mouse and yeast as organisms. The 3426 and 3725 tables are human protein entries, and no yeast entries appeared among the dominant database species. The host cells of those two sets are therefore not established either.

## Sources not read

- bioRxiv preprint 10.1101/2025.04.01.646536 full text: bioRxiv returned HTTP 429 (error 1015) and Europe PMC PPR997264 returned HTTP 500. Its abstract matches the paper's.
- Europe PMC supplementaryFiles for PMC12413550: the download timed out incomplete. The spreadsheet source data were taken from the publisher instead. The image (tif) source data were not read.
- .d.7z archives (about 5 GB each) were not downloaded.

## What would unblock it

A run-to-sample table from the submitters (PRIDE contact or corresponding author) giving, for each of the 64 runs: experiment type, cell line and organism, bait or control antibody, amino acid condition, time point, biological replicate, and whether the "_re_" runs (Sample22-24 of set 3725) are reinjections. It also needs the protocols for the AP-MS and TUBE-MS sets.

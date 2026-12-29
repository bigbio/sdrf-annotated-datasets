# PXD060361: BLOCKED

## Reason

The dataset is TMT-multiplexed and no source states which reporter channel carries which sample. No SDRF was built.

The design is known: wild-type PAO1, higA, higB and higBA mutants of *Pseudomonas aeruginosa* PAO1, three biological replicates each (12 samples), cultured in BHI, pooled after labelling and split into 10 high-pH fractions. The deposit has 10 raw files (P20210602373_F1 to F10). The deposited result file is set up with a 16-channel TMTpro method (126 to 134N). Neither the channels used nor their assignment to the 12 samples is recorded.

## What would unblock

A table from the submitters or the service provider (Applied Protein Technology, project P20210602373) giving, for each TMT channel, the strain and biological replicate, including the four unused channels if only 12 of 16 were used. The Proteome Discoverer 1.4 quantification export behind Supplementary Data 1, with its channel or ratio definitions, would also serve.

## Evidence checked

| Source | Result |
|---|---|
| PRIDE record and file list | Design only; no channel map. |
| Article full text (PMC12552656) | 12 samples, "TMT 16-plex"; no channel assignment. |
| Supplementary files MOESM1 to MOESM9 (PMC open-access bucket) | Supplementary Data 1 lists fold changes by mutant; Data 2 to 4 list reagents, strains and primers. No channel assignment found in Data 1 to 4 (text of the first rows and matching strings), the Supplementary Information or peer review PDFs (keyword search), or the source data workbook (sheet names and matching strings). |
| figshare 10.6084/m9.figshare.25913203 | Prism files. The Fig. 4 and Supplementary Fig. 6 files were searched as strings; matches are survival-plot labels only. |
| Deposited P20210602373_F.msf (queried by byte range) | Study definition has 16 samples with default names "P20210602373_F - [channel]" and empty factor values. |
| Deposited FASTA | Sequence database only. |
| Raw files | Headers not read; reporter intensities not analysed. |

A map was not inferred from reporter intensities (for example, loss of HigA or HigB signal in knockout channels) or from reproducing the published fold changes. That would be a reconstruction with no independent record to check it against, and it could not order the replicates.

## Conflicts to resolve when unblocked

| Item | PRIDE record | Article | Deposited .msf |
|---|---|---|---|
| Instrument | Q Exactive HF | Q Exactive | input files record "Orbitrap Exploris Slot #10389" |
| Search | Mascot 2.2, Proteome Discoverer 1.4 | Mascot 2.2, Proteome Discoverer 1.4 | SequestHT, Proteome Discoverer 2.4 |
| Modifications | not stated | fixed TMT 16-plex (N-term, K), variable TMT (Y) | static TMTpro (K, N-term), static carbamidomethyl (C), dynamic oxidation (M) |

- The exact instrument model should be read from the raw headers.
- The .msf also gives trypsin, 2 missed cleavages, 20 ppm precursor and 0.1 Da fragment tolerance.
- The .msf lists 13 input files. F2, F3 and F10 each appear twice; the deposited files match the sizes of the "(2)" versions for these three. The earlier F2, F3 and F10 acquisitions are not deposited.

## Public links

- https://www.ebi.ac.uk/pride/archive/projects/PXD060361
- https://doi.org/10.1038/s41467-025-64071-0
- https://europepmc.org/articles/PMC12552656
- https://doi.org/10.6084/m9.figshare.25913203.v1

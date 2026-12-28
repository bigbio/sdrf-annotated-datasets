# PXD033001 blocked

Reason: no channel-to-sample map. The 240 runs are TMT10_ sets named TMT<set 1-20>_<fraction 1-12>.raw, but none of the sources read says which of the Diversity Outbred mESC lines is in which TMT set and channel.

Unblock: the submitter or authors supply a table of TMT set, reporter channel and cell line ID (PB... _repA), including what occupies the 10 channels not accounted for by the 190 lines (20 sets x 10 channels = 200).

## Established

- PRIDE project: https://www.ebi.ac.uk/pride/archive/projects/PXD033001
- Publication: PMID 37082146, DOI 10.1016/j.xgen.2023.100283, PMCID PMC10112288
- Organism: Mus musculus; material: embryonic stem cells from 190 Diversity Outbred lines (paper; PRIDE record).
- Table S1 lists 190 sample IDs with sex and genotype at the Lifr locus, and normalized protein abundances. It has no TMT set or channel column.
- Deposit: 240 RAW and 240 mzIdentML files; no experimental design or sample sheet.
- TMT10plex labelling (126 to 131N); Lys-C then trypsin; basic-pH reversed-phase fractions, 12 analysed per set (paper and PRIDE protocol).
- Instrument: Orbitrap Fusion (PRIDE record; method header of TMT1_1.raw, which names an MS3 10plex TMT method).
- Search (TMT1_3.mzIdentML): static TMT (+229.162932) on peptide N-term and K, static carbamidomethyl C, variable oxidation M.

## Where the map was looked for

- PRIDE file list and project record.
- Article page at PMC and supplements mmc1, mmc3 to mmc8 and mmc10 and Table S1 (mmc2) from the publisher's file server. PDFs were searched for TMT, bridge, plex, channel and replicate.
- figshare 10.6084/m9.figshare.22012850: data description, and a string search of DO_mESC_proteomics.RData for TMT, reporter channel, batch, plex, channel and bridge names. No set or channel assignment was found. The other RData objects in data.zip were not opened; the description lists no TMT design among them.
- One mzIdentML file (TMT1_3) was searched for PB35 sample IDs; none found.
- The study website http://do_mesc_proteomics.jax.org/ (index page links only).

## Not reached

- Its code repository on GitHub (github.com/selcant/Aydin_et_al_website) was not accessible in this session.
- The bioRxiv preprint full text (10.1101/2022.04.22.489216) returned HTTP 429.
- `sdrf-tools channel-evidence` failed on a Europe PMC HTTP 500.

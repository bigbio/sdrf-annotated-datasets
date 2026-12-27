# PXD015427: BLOCKED (channel-to-sample and temperature map not available)

## Reason
All 1145 deposited runs are TMT10. Each channel is a different temperature, or a combination of
temperature, compound concentration or vehicle, and animal. No source that could be read states
which channel holds which of these. No SDRF was built.

What the published article (Methods) does state:
- In vivo panobinostat study (rat liver, lung, kidney, spleen): each TMT10 set holds five extracts of one
  vehicle-treated rat and five of one panobinostat-treated rat at five temperatures (37 C and four others);
  three sets give a 13-temperature gradient. The layout is in Supplementary Fig. 7a, which was not retrieved.
- 2D-TPP: each TMT10 set holds four concentrations and one vehicle at two consecutive temperatures; six sets
  per experiment. Channel order and the temperatures per set are not stated.
- TPP-TR: ten temperatures from 37 C to 66.3 C. The individual values and channel order are not stated in the article.
- An overview of all LC-MS/MS experiments is Supplementary Data 22, which was not retrieved.

Applying the usual TPP channel order from other protocols would be an assumption, so it was not done.

## What was checked
| source | result |
|---|---|
| PRIDE record and file list | 1145 .raw.rar, 1480 Mascot .dat, 1 xlsx; no design or channel file |
| sample_mapping_TSA_in_tissues.xlsx (PRIDE) | maps preparation numbers to study, species, tissue or cell line, instrument; no channels or temperatures |
| Headers (first 3.5 kB) of all 1480 .dat files | search settings and source run name; only the header was read |
| Related deposits PXD015373, PXD015397, PXD016277, PXD015458 (file lists) | the same mapping xlsx (PXD015373, PXD015458) or metabolomics file maps (PXD016277) |
| Published article (https://www.huber.embl.de/pub/pdf/Perrin-NatBioTech-2020.pdf) | Methods as above; Code availability: on request |
| bioRxiv preprint 10.1101/500306 (PDF) | no Methods, no channel map |
| bioRxiv supplementary page of the preprint | HTTP 429 |
| nature.com, doi.org, static-content.springer.com supplementary files | HTTP 503 on repeated tries during this session |
| Europe PMC (PMID 31959954) | not open access, no PMCID, no supplementary files |
| figshare search by DOI; Zenodo keyword search | nothing for this study |

## What would unblock it
1. Supplementary Data 22 and Supplementary Fig. 7a of 10.1038/s41587-019-0388-4 (fetch from the publisher
   when it is reachable, or supplied by a person).
2. If those do not give channel order for every set (TPP-TR and 2D-TPP), a channel/temperature sheet from the authors.
3. The study assignment of 128 runs whose preparation numbers are not in the mapping xlsx
   (P0170070, P0170080, P0184718, P0184728, P0189540, P0189550).

## Kept partial work
PXD015427.run-inventory.tsv: one line per deposited run with preparation number, study from the depositor
mapping, and Mascot search settings from the .dat headers. It is not an SDRF and holds no channel assignments.

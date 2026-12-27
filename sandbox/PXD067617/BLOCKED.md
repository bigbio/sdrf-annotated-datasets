# PXD067617 - BLOCKED

**Project:** Identifying Ceramide Protein Interactions using PISA (mouse primary proximal tubule epithelial cells).
**Publication:** Nicholson et al., Cell Metab 2026, PMID 41232539, PMC12700610 (author manuscript), https://doi.org/10.1016/j.cmet.2025.10.006

## What the deposit contains

- 12 Thermo `.raw` files (`eb10129` to `eb10140`), with matching `.mzXML` and Comet `.mzid` files.
- The paper and PRIDE protocols state TMTpro 16plex labelling, one pooled set, offline fractionation
  (96 fractions consolidated into 24), and three treatments: vehicle (DMSO), C2-ceramide and
  C2-dihydroceramide, 50 uM for 30 minutes.

## Why no SDRF is proposed

No source read states which TMTpro channel holds which sample, how many replicates each treatment has,
or which channels are unused. Every row's channel, treatment and replicate would have to be invented.

## Sources checked

| source | result |
|---|---|
| PRIDE project record and file list | No sample sheet or design file. |
| Publication full text (`https://pmc-oa-opendata.s3.amazonaws.com/PMC12700610.1/PMC12700610.1.txt`) | No channel table; the PISA results are cited as Table S6, which is not in this text. |
| Supplement (Table S6 `mmc3`, Data S1 `mmc7`) | Not read. Europe PMC `supplementaryFiles` answers that the article is not open access; `europepmc.org` is refused by the session network policy; BioStudies has no `S-EPMC12700610` study. |
| Comet `.mzid` (`615291_eb10129_...`, search protocol and modifications) | Search settings only; no sample names seen. |
| Raw header of `eb10129.raw` (first 3 MB) | Sample id `JV540_a1` and a `Pro16` method name; no channel or treatment names. |

Reporter ion intensities were not used to assign channels.

## What would unblock it

The TMTpro 16plex channel-to-sample table (channel, treatment, biological replicate, unused channels),
from Table S6 if its columns name the channels, or from the submitter; and the fraction number of each
of the 12 raw files.

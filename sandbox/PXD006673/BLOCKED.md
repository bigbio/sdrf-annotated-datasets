# PXD006673: BLOCKED (no TMT10 channel-to-sample map)

## Reason
The design is TMT10plex in three sets. The supplementary methods (file rhe-17-1805-File004.docx) say each 10-plex holds a
PromoCell commercial control (C-14070) plus 3 tissues (low-grade articular, high-grade articular, osteophytic cartilage)
from 3 individuals. No public source read says which of 127N, 127C, 128N, 128C, 129N, 129C, 130N, 130C, 131 carries
which individual and tissue.

The only channel-level statement is in the deposited Proteome Discoverer study definitions: channel 126 has
SampleType "Control" in all searches read; the other nine are "Sample" with default names ("<file set> - [127N]"),
and no study factors are defined. Reading 126 as the PromoCell control is an inference from that flag.

## Sources read
- PRIDE project record, file list and README.txt (no mappings).
- Article full text, PMID 29741735, DOI 10.1093/rheumatology/key101 (PMC6055583).
- Supplement key101_suppl_data.zip from the PMC Open Access bucket: methods docx text and CSV headers (result tables);
  the Europe PMC supplementaryFiles endpoint returned HTTP 500. The two supplementary figure images were not viewed;
  their captions describe a femoral head and histology.
- AnalysisDefinition XML of 21JUL16_OA_HIP_set01, 29JUL16_OA_HIP_set01_final, 24JUL16_OA_HIP_set02 and
  27JUL16_OA_HIP_set03 .pdResult (HTTP range reads). The .msf files and result tables were not read.
- Header (first 256 KiB) of one raw file per set and of one repeat-pool run: method and path strings, no sample names seen.
- No code repository link found in the article text. `sdrf-tools channel-evidence` timed out on www.ebi.ac.uk.

## What would unblock it
A table from the authors giving, for each of the three sets and each channel 126-131, the individual, the tissue
(low-grade, high-grade, osteophytic) or control, ideally with each individual's age and sex.

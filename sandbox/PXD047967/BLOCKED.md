# PXD047967: BLOCKED (channel-to-sample map not established)

## Reason

The deposit is one TMTpro 16-plex set (25 raw files, fractions F01-F25, "plex1") from patient-derived
AML cells that the PRIDE protocol calls DF16835, treated with 100 nM FHD-286 for 48 h or left as control.
No source read says which TMT channel holds which sample (treatment, replicate), how many replicates
there are, or whether any channel is unused or a pool/reference. An SDRF would need an invented
channel map, so none was built. No SDRF, evidence manifest or provenance record was written.

## Sources read or tried

- PRIDE project record and file list of PXD047967: 25 raw and 25 pepXML files; no design file or sample sheet.
  https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD047967
- Header of one pepXML (F25, first 60 kB): MSFragger 3.5 search settings; no channel or sample names seen.
  The other 24 pepXML files were not opened.
- Fiskus et al., Blood Cancer J 2025 (PMID 40089460, PMC11910597): full text and the Fig. 4 legend
  (100 nM FHD-286, 48 h, TMT total proteome; no channels or replicate count). Supplement MOESM1-4 from
  Europe PMC: figure legends, figures, table and checklist. The "Supplemental Materials and Methods"
  that the text refers to is not among these files.
- Fiskus et al., Blood 2024 (PMID 38437498, PMC11830987), which also cites PXD047967: article page read.
  Its supplement (BLOOD_BLD-2023-022832R2-mmc1.pdf, "Supplemental Figures, Table, Methods, and References")
  was NOT obtained: Europe PMC supplementaryFiles says the article is not open access; the PMC link returns
  a browser-check page; the publisher returns HTTP 403. These refusals were not worked around.
- Preprint of the Blood paper (bioRxiv 10.1101/2023.09.28.560054): full PDF; no channel map, and no
  supplemental methods in it. No supplement link was found on its supplementary-material page.
- PMID 36977823 (PMC10244173): mentions the DF16835 PDX model; no TMT experiment map.
- Sibling projects: PXD055994 (MOLM13 and MLL1r cells, other study arm) project record and file names;
  PXD047965 (TMT10 MOLM13 runs) file names, no design file. The community SDRF deposited with PXD055994
  was not opened.
- Data availability statements point only to PRIDE and GEO (RNA/ATAC/ChIP data).
- `sdrf-tools channel-evidence` failed with a read timeout; the ladder was worked by hand.

## What would unblock it

One of:
1. The channel table for plex1 (16 TMTpro channels: treatment, replicate, unused or pooled channels) from the
   submitter (Baylor College of Medicine Mass Spectrometry Proteomics Core) or the authors.
2. The Blood 2024 supplemental PDF, downloaded by a person, if it contains that table (not known).

## Notes for a later annotation

- Search settings in the F25 pepXML: strict trypsin (KR) with 2 missed cleavages (protocol: Lys-C and trypsin);
  precursor 20 ppm, fragment 0.02 Da; fixed Carbamidomethyl C and TMTpro K (304.207); variable Oxidation M,
  protein N-term acetyl, peptide N-term TMTpro, pyro-Glu/ammonia loss.
- Conflict: the PRIDE protocol names an NCBI RefSeq database; the pepXML names GENCODE v42.
- The protocol says 24 peptide pools; 25 raw files (F01-F25) are deposited.
- PRIDE's text mentions TMT10 for MOLM13, but the files in this accession are the TMT16 set only (by file name);
  the TMT10 MOLM13 runs are in PXD047965.

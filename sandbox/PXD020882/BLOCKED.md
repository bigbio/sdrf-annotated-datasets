Reason: No channel-to-sample map. The 24 fractions (esf_2107-esf_2130) are one TMT 11plex set (quantitation method stated in the deposited pepXML), but no source read says which compound, dose, time point or DMSO replicate is in which channel, or which of the study's experiments this set is.
Unblock: Submitter (or curator with the authors) provides the TMT channel-to-sample table for set esf_098: compound, concentration, treatment time and replicate per channel, including empty channels.

Checked:
- PRIDE project record and file list: 24 raw files and one pepXML; no design or sample table.
- Deposited pepXML, first 400 kB (search and quantitation settings, job log): TMT 11plex, no channel or sample names.
- Paper (PMID 33007217, PMC7855594), text via NCBI efetch: describes MM.1S treatments but no channel layout and no assignment of experiments to the four accessions (PXD020873, PXD020881, PXD020882, PXD020865).
- Supplement (Data S1, figures): not read. Europe PMC supplementaryFiles answered "not open access"; publisher file URLs returned 404; PMC file URLs returned an HTML page instead of the file. Not pursued further.
- sdrf-tools fetch failed (Europe PMC HTTP 500), so sources were read directly from the REST endpoints.

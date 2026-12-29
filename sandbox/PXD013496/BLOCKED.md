Reason: failed review: SILAC standard replicate numbering and source naming.
Unblock: apply the second review's repair and pass a new independent review.

The draft PXD013496.sdrf.tsv names the heavy SILAC master mix with one source name and numbers its rows 1-72 as technical replicates. 69 runs therefore carry two technical replicate values, and `sdrf-tools structure` and `parse_sdrf convert-openms` reject the file.

Suggested repair (second review): give each heavy row the technical replicate of the light row in the same run, name the standard once per light sample, keep its biological replicate and pooled sample as `pooled`, state in the manifest that all these names are one master mix, and correct the `techrep-heavy` claim and limitation.

The draft covers the tunicamycin dose response only. The sample, dose, replicate and file mappings of the light rows matched the sources in the second review. The provenance record keeps all entries.

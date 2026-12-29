# PXD066817 annotation blocked

Reason: no-sample-map. No source read states which human background, bovine:human ratio, workflow (Neat or Proteograph, and which nanoparticle well) or replicate any of the deposited mzML files holds. File names carry only an experiment code, plate code, an X number (or XRC) and a suffix; the mzML headers read give sample name 'RA1' and no sample description. The deposited report.tsv and seer_swath_convert_PEP.txt identify runs by numeric IDs (report head: raw/322509.mzML), with no table linking them to the deposited file names. Supplementary Table S3 is keyed by background, ratio, workflow and replicate, not by file or run ID.

Unblock: A table giving, for every deposited mzML file (and its numeric run ID in report.tsv), the human background, bovine:human ratio, workflow, nanoparticle well, replicate and the role of the XRC files. (submitter)

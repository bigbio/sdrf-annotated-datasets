# PXD058047: raw data files are incomplete

diaPASEF whole proteome of SJSA-1 cells treated with navtemadlin and two photoaffinity probes (6 conditions, 4 biological
replicates, 24 runs).

None of the 24 raw archives contains `analysis.tdf_bin`, the file with the mass spectra. Every archive has a placeholder
`analysis.tdf_bin_Error.txt` ("This file cannot be downloaded") and an `___All_Errors.txt` that lists the missing files.
The frame table in `analysis.tdf` shows that 6.9 to 9.2 GB per run are missing. The runs cannot be reprocessed.

The SDRF here is a complete draft: samples, replicates, treatments and acquisition settings are documented. One point is open:
the deposited design file gives 50 nM navtemadlin for the probe plus navtemadlin samples, the paper (Figure S5) 10 uM.

To unblock: the submitter uploads the complete `.d` folders. Then check the file names, remove `blockers` from the manifest,
get a new review and move the folder to `datasets/`.

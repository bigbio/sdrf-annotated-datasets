# PXD031738

Reason: files-missing. No vendor raw file is deposited. The deposit holds only .mgf peak lists, .mzid and .group search outputs; the searches name "Mpi01 A .wiff" and "Mpi01 B .wiff", which are not deposited.

Unblock: The submitter deposits "Mpi01 A .wiff" and "Mpi01 B .wiff" (with their .wiff.scan companions), or a maintainer explicitly accepts the peak lists as data files.

PXD031738.sdrf.tsv is a partial file: its sample and channel map is evidenced, but comment[data file] names the .mgf peak lists.

Open review finding: the two .mzid search settings record iodoacetic acid for cysteine alkylation, while the SDRF gives Methylthio (the protocol states MMTS and spot-checked spectra support it). The second review holds that a maintainer has to accept Methylthio (recorded as a correction) or ask for Carboxymethyl.

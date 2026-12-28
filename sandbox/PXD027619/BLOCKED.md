# PXD027619 - blocked

Reason: it cannot be established which trypsin, V8 and chymotrypsin runs come from the same protein preparation, so the biological samples and their replicate numbers are not settled. The second independent review failed on this.

The draft SDRF here joins replicate n of the three enzyme tables (Tables S4-S53) into one source per cell line and Fringe (57 sources). That link is inferred. The paper says each replicate preparation was digested with trypsin, chymotrypsin or V8, but no source says that replicate n is the same preparation across enzyme tables. Some runs joined this way were acquired months apart, and the U-2 OS empty-vector V8 table has five replicates against four in the other two. `comment[technical replicate]` depends on the same grouping. Splitting the sources by enzyme (the first draft) was also unsupported and failed the first review.

What does hold: all 184 deposited raw files are covered, and cell line, Fringe, enzyme and within-table replicate number match Tables S4-S53.

Unblock: the authors state, for every run, which purification (biological replicate) it was digested from, and whether two files of one replicate are reinjections or separate digests.

Also open (minor): use the label `NIH3T3` for the NIH 3T3 rows; Table S51 names `FL101320_101620_LONG_4.raw` as `FP101320_101620 LONG_4`.

# PXD049001 — BLOCKED

Reason: The relationship of `Sample2_1.raw` and `Sample2_2.raw` is not stated by any source. Both belong to validation Sample 2 by file name, but they were acquired from different vials (BB2 and BB1) under different original names (`DT.raw` and `AT_201121095649.raw`, RAW headers), and the meaning of DT and AT is unknown. The deposited `Search_data.xlsx` (sheet `Sample 2`) reports them together as one sample, `F2: Sample, DT/AT`; neither it, the publication, its supplement (Table S3 lists one collection date for Sample 2) nor the PRIDE record says whether DT and AT are two parts of one preparation, two preparations, or two specimens. The SDRF draft encodes them as `comment[fraction identifier]` 1 and 2 of one source, which is an inference.

Unblock: A statement from the submitters or authors of what `DT` and `AT` are and how the two files relate (fraction, replicate preparation, or separate specimen). Then correct the two rows and move the folder back to `datasets/PXD049001/`.

The other 56 rows have no open point of this kind. The SDRF passed `parse_sdrf validate-sdrf` while under `datasets/`; its evidence manifest and provenance record are kept here unchanged.

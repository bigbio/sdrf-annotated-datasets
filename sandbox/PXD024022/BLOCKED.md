Reason: no usable raw data file. The deposit is the flattened contents of Waters .raw folders, apparently two acquisitions merged with same-named files overwritten; no deposited name can go in comment[data file].
Unblock: submitter redeposits each acquisition as a complete .raw folder or zip and states which sample each run is.

Checked
- PRIDE record and full file list (85 files; no .raw unit or archive; 2 MGF peak lists, 2 PLGS spreadsheets).
- Europe PMC full text of the paper (doi 10.1038/s41467-021-21814-z).
- _HEADER.TXT, _extern.inf, _FUNCTNS.INF, _INLET.INF, and scan indexes _FUNC001-005 and 022.
- Both result spreadsheets (260 kDa band and F40 band).

The deposit holds no .raw folder or archive: the internal files of Waters acquisitions lie loose in one directory, so no deposited file name identifies a run. They appear to mix two acquisitions. _HEADER.TXT names one run (Acquired Name AA_F40-Patrick, Sample Description 'F40 Band', MSe method, 60 min), and _FUNCTNS.INF and _extern.inf list 3 functions, but _FUNC001 to _FUNC022 are present; scan indexes _FUNC004, _FUNC005 and _FUNC022 span retention times outside that layout (from 12.3 min to 69.7 min, and up to 109.6 min). Inference: these are left over from the DDA run of the 260 kDa band (90 min gradient in the protocol), whose same-named files were overwritten. The other deposited data are PLGS peak lists (260KDa_FIS.mgf, F40_band_MSe.mgf) and result spreadsheets, which are not raw data files.

Not checked: supplementary files of the paper and the OSF source data; they cannot supply the missing raw files.

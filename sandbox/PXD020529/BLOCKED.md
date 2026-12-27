# PXD020529: BLOCKED (duplicate of PXD002952 raw data)

## Reason
PXD020529 (CRANE de-noising method study) contains no newly acquired data. It reprocesses the
public multicentre SWATH benchmark of Navarro et al. 2016 (PMID 27701404, PXD002952).

- PRIDE sample processing protocol: "The data used in this study was obtained from a source in
  the public domain: [Proteome Xchange Consortium (Identifier PXD002952)]".
- PRIDE data processing protocol: the PXD002952 wiff files were converted to Toffee (.tof), then
  de-noised with CRANE.
- File list: 96 .tof files = 48 format conversions + 48 CRANE-denoised versions. No wiff or other
  acquired raw files are listed. The other 16 files are libraries and result tables.
- All 48 run names match, case-insensitively, the 48 comment[data file] stems of the published
  datasets/PXD002952/PXD002952.sdrf.tsv (48 of 48, both for conversions and de-noised files).

An SDRF here would register the same 48 acquisitions, and their samples, a second time.

## What would unblock it
A project decision to annotate derived (converted or de-noised) files of reprocessing submissions.
The sample annotation would then be taken from the PXD002952 SDRF. Otherwise nothing is needed:
PXD002952 is already annotated.

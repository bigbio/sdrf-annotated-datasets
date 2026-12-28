# PXD028695: BLOCKED

Reason: The study compares rat flea salivary glands 1, 2 and 3 days after blood feeding (4 pooled samples per day, 12 runs), but no source read maps the 12 RAW files to day or replicate. Checked: PRIDE record and file list, the paper (author manuscript), supplementary document mmc1.docx, the headers of all 12 SQT files and the first 4 MiB of all 12 RAW files. RAW sample names are only "Sample" (the two -1L runs) and "Sample1" to "Sample12" with Sample3 and Sample7 absent. The per-sample supplementary tables that the supplement links to return HTTP 404.

The accompanying SDRF is a partial draft: 12 rows, `characteristics[sampling time]` = not available, no factor value, no biological replicate. It assumes one pool per file, which is not stated by any source.

Unblock:
- Obtain from the authors (corresponding lab of J Proteomics 2022, doi 10.1016/j.jprot.2021.104476) a table of RAW file, days after feeding and replicate number, or a working copy of supplementary tables 1 and 2 with per-run identifiers.
- Ask them to confirm how PI21-24890-1L and PI21-24892-1L relate to the 12 pools (Sample3 and Sample7 are missing from the C1 series).
- Then add the sampling time, factor value and biological replicate to samples.tsv, rebuild, revalidate and review.

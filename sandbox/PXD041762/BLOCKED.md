# PXD041762 - BLOCKED

Reason: no source states which patient, time point (admission, 3 months, 6 months) or sex any run holds. The 195 mzML files are named only by plate well (REC-2349_A1 ... REC-2349_P2_H12, plus _02 runs).

Unblock: the submitter provides a table mapping each mzML file to a patient pseudonym, time point and sex (ideally age), marking any QC, pooled or repeat injections and stating which of each repeated well was used.

Checked:
- PRIDE project record and file list: no design or sample table among the files (mzML, one .sky, one .skyd).
- Skyline document REC-2349_Russell_v2.sky: replicate names are well codes (standards/QC named separately); sample replicates carry no annotation values. The annotation definitions present (e.g. "Bear ID", "Pregnancy") do not belong to this study.
- Header of one mzML (REC-2349_A1): file paths and acquisition time; no sample identity seen.
- Paper (PMC10775146), full text: reports 74 patients sampled at three time points and says measurement order was randomized with Omixer; gives no per-run assignment.
- Supporting information PDF (figshare 24728712, md5 matching the paper XML): headings are Table S1 (protein panel), Table S2 (cohort baseline), Figure S1 (protein clusters); no run or well mapping found.

Also noted: 74 patients x 3 time points would be 222 samples, but the Skyline document has 192 well-named sample replicates.

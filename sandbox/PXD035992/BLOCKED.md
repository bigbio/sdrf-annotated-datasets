# PXD035992: BLOCKED

Reason: contradicting-evidence - the TMT channel map of the MCF7 and THP-1 sets differs between Figure 1A and the authors' Dataset S1 matched to the deposited search exports; the five T_KY_1_149_SI_MCF7 runs are not described by any source.
Unblock: the submitter states the channel of every sample for MCF7 and THP-1, and what the five SI runs hold (sample, channel layout, fraction numbers).

## Channel map (samples in order rep1, rep2)

| set | CHX | Puro | ANM | DMSO | booster |
|---|---|---|---|---|---|
| Figure 1A (all cell lines) | 126, 127N | 127C, 128N | 128C, 129N | 129C, 130C | 131 |
| Dataset S1 + CSV, A549 and Jurkat | 126, 127N | 127C, 128N | 128C, 129N | 129C, 130C | 131 |
| Dataset S1 + CSV, MCF7 | 126, 127N | 128C, 129N | 127C, 128N | 129C, 130C | 131 |
| Dataset S1 + CSV, THP-1 | 126, 127N | 127C, 128C | 128N, 129N | 129C, 130C | 131 |

Method of the match: PSMs matched by peptide, XCorr and PPM (3,000 per cell line); each S1 column is a constant
multiple of exactly one CSV "Adjusted Intensity" channel.

## Sources checked
PRIDE record and file list; article full text and Figure 1A; supplement (PDF and Dataset S1 read in detail,
Datasets S2 to S10 headers only or not needed); the four deposited CSV exports; headers of all 100 raw files;
method text of one raw file of each acquisition series; Cellosaurus.

## Draft
PXD035992.sdrf.tsv: 855 rows (95 runs x 9 channels). It follows Dataset S1 for MCF7 and THP-1 and leaves out
the five SI runs. It is a draft for sandbox/, not for datasets/. No review was run or recorded.

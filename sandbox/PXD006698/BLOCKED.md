# PXD006698: draft only, run-to-bait map not stated by any source

Reason: the 85 raw files have numeric names (39492.RAW to 51992.raw) and no sample information in their headers. No source lists run and bait together.

Unblock: the submitters give the bait of each raw file (or GFY search number). Alternatively a maintainer accepts the match described below;
the draft then needs its independent review before it moves to `datasets/`.

What the draft SDRF rests on (80 rows, 78 baits and 2 controls):

- Raw file to SEQUEST set (GFY number): proven for all 85 pairs by scan numbers and precursor masses.
- SEQUEST set to bait: spectral counts recounted from the deposited output were compared with all 92 columns of Table S2. In the 80 assigned sets
  94 to 100% of the published preys are found (median 99%) and 50 to 84% of the counts are identical (median 72%); the next best column reaches at most
  40%. Each column is claimed once. Bait enrichment was not used.
- Why this is not enough for `datasets/`: the match is not exact, the authors' filters are not published, the thresholds for the low-resolution sets were tuned
  on one set, and the acceptance cut-off was adjusted after the results were seen.

Not assigned: 39497.RAW, 48166.raw, 49369.raw, 50440.raw, 51990.raw. Baits of Table S2 without a run: DUSP12, DUSP21, TPTE2.

Checked without finding a run list: PRIDE record, paper, Supporting Information (PDF and all eight Excel files), SEQUEST archives, headers of all 85 raw files.
The 85 `_dta.tgz` archives (peak lists of the same spectra) were not opened, apart from the start of two.

Note for reuse: the headers name four instruments (Orbitrap Elite, Velos Pro, LTQ Velos, Orbitrap Velos Pro), against LTQ Orbitrap Velos in PRIDE.

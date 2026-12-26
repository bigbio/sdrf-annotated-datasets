# PXD035771: not ready for datasets/

The text below is the annotating agent's report.

# PXD035771: BLOCKED (channel map incomplete)

Synechocystis sp. PCC 6803, TMTpro 16-plex (total, membrane, soluble; 33 files) and TMT10 x2 (iron deficiency; 22 files).

Why blocked: some loaded TMTpro channels cannot be tied to any sample.
- The paper is not open access (abstract only in Europe PMC); PRIDE protocols stop before labelling; no mqpar or design file is deposited.
- The ACS figshare supplement (pr2c00759_si_002..011) names samples but not channels and not the unreported channels.

What was recovered by matching supplement intensities exactly to the deposited proteinGroups reporter columns
(MaxQuant index; TMTpro order 126..134N assumed):
- Total: idx2-4 Ctrl1, 5-7 COLD, 8-10 HEAT, 11-13 DARK, 14-16 N. idx1 unassigned.
- Soluble: same pattern as Total. idx1 unassigned.
- Membrane: idx2-4 Ctrl1; COLD_1=5, COLD_2=1, COLD_3=7; HEAT_1=9, HEAT_2=10; 11-13 DARK; 14-16 N. idx6 and idx8 unassigned.
- TMT10 set 1: 1-3 total Ctrl2, 4-6 membrane Ctrl2, 7-9 membrane Fe, 10 POOL1.
- TMT10 set 2: 1-3 total Fe, 4-6 soluble Fe, 7-9 soluble Ctrl2, 10 POOL2 (set 1/2 = WY_1/WY_2 assumed).
The unassigned channels carry signal comparable to the other channels, so they are not empty.

Unblock: the paper's Methods (channel assignment) or the authors stating what 126 (total, soluble) and 129N/130N (membrane) contain.
No SDRF was built.

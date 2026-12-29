# PXD008422

Reason: the second independent review failed. `comment[technical replicate]` differs between channels of the same run in 34 of 36 runs, so `sdrf-tools structure` fails and `parse_sdrf convert-openms` puts 22 files into two fraction groups each.
Unblock: write one SDRF per analysis set (90-day; 90+42-day) with technical replicates 1-2 within each, give the pooled reference one source name per multiplex, give the second channel of animal 910100 its own source name and record the uncertainty, drop factor value columns that become constant, then review again.

## Open points
- Animal 910100 appears in two channels (90-day Set2-116 and Set4-116). No source read shows whether this is a repeated sample or a mistyped ID.
- The first review asked for one source name for the pooled reference; the second asks for one per multiplex.
- The sample, channel and attribute map matched the deposited MAGE-TAB in all 240 rows, and the search settings matched all 18 search headers.
- Minor: the evidence manifest says search parameters came from one search per experiment; all 18 headers agree with the SDRF.

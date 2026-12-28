# PXD072090: draft, review not passed

Tandem affinity purification of tagged ubiquitin (HBT-xUB) from HEK293T cells to find substrates of the E3 ligase RNF38
(34 runs, 22 samples).

The draft passes `parse_sdrf validate-sdrf`, but two independent review rounds failed. Round 1 asked to remove MG132 and DMEM from
six runs the paper does not describe (done). Round 2 left one important finding:

- `characteristics[biological replicate]` has numbers without a source for `li_02`, `li_03`, `li_04` and `junyin_li_02`. The column
  has no reserved word for an unknown replicate, so it has to be removed from the whole file. P1-P3 and C1-C3 of the paper stay
  visible in the source names.

The reviewers confirmed the rest: files, the sample map, technical replicates, acquisition and search settings.

Note for reuse:

- PSM counts link Table S1 to the runs: P1 = li_01, P2 = junyin_xrnf38_lmrd, P3 = junyin_xrnf38_mlre, C1 = junyin_li_01,
  C2 = junyin_20ips_01 / junyin_ip_01, C3 = junyin_20ips_04 / junyin_ip_04.
- `junyin_20ips_NN` and `junyin_ip_NN` are two measurements of one sample (input files of the combined .pdResult files).
- The paper names an Orbitrap Fusion; all 34 raw files were written by a Q Exactive Plus.
- No source identifies `li_02`, `li_03`, `li_04` and `junyin_li_02`; the submitter would have to.

To unblock: remove the column, update the manifest, get a new independent review, move the folder to `datasets/`.

# PXD020690: BLOCKED

Reason: spec-limitation. 40 of 46 runs are purified recombinant human DJ-1 (expressed in E. coli), so no organism part exists. `sdrf-tools rules` rejects `not applicable` for Homo sapiens unless the material type is synthetic; `synthetic` or `multicellular organism` would be false.

Unblock: a curator convention or rule change for characteristics[organism part] on recombinant/purified proteins, then re-run `sdrf-tools rules` on the four affected files.

The run-to-sample map is complete (run names plus raw-header sample descriptions). Six partial SDRF files are kept. The two HeLa files pass all checks; recombinant-ptm, recombinant-disulfide, hdx and hdx-peptide-id fail only the organism-part rule.

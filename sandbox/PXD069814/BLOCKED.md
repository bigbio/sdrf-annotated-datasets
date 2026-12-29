# PXD069814: BLOCKED

Reason: no-sample-map. Seven of 285 raw files (Ac_Ao1, Ac_Ao51, Lh_Ao81, PA_Ao42, PA_Ao43, PA_Ao44, PA_Ao45) have no stated sampling site or life stage.

Unblock: the submitter states site, life stage and role (sample, repeat, blank, excluded) of these seven runs, or a curator finds them in the Dryad data (doi:10.5061/dryad.k0p2ngfn6, which answered HTTP 403 here).

Details:
- Paper supplement MOESM6 (PMC13710165) gives site and life stage for 277 run stems, matching the 277 peptide samples of Table S3.
- PA_Ao2_file2 has internal raw name PA_Ao2 (acquired a week later); drafted as technical replicate 2 of PA_Ao2.
- PA_Ao42 to PA_Ao44 have unusually small files; their role is not stated.
- Draft PXD069814.sdrf.tsv: 285 rows. The seven runs carry "not available" for site and life stage. It passes validate-sdrf with --use_ols_cache_only (warnings: tadpole and metamorph not matched in EFO, biological replicate column absent).
- Biological replicate is omitted: the template rejects "not available" and the seven runs have no stated identity.
- Infection status comes from supplement MOESM7 (277 samples).
- Modification list in the draft is the main set observed in the deposited PEAKS output, not a confirmed search setting; review before use.
- No provenance record was written and no independent review was done.

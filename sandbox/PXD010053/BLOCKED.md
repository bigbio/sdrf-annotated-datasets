# PXD010053: not ready for datasets/

The text below is the annotating agent's report.

# PXD010053 - BLOCKED

No SDRF was built. 98 raw files (Wang et al., PNAS 2020, PMC7022181).

## What is established
- Each raw header keeps the acquisition file name, which maps the deposited name to condition and triplet or fraction (kept in evidence_dl/rawhdr.json, per-run method settings in evidence_dl/run_methods.json). The in vitro kinase assays are triplets; in vivo ABA and low-K sets are WT triplets; cold, flg22, H2O2 and NaCl are 6 high-pH fractions each and mannitol is 8.
- Per-run settings from the raw methods: CID 30 or 35 (ion trap) or HCD 35 or 40 (Orbitrap); Orbitrap Velos Pro for 80 runs, LTQ Orbitrap Velos for 18.

## What blocks
- The three runs of each condition were injected from one autosampler position (for example ABA-invivo-1..3 all A02, MPK6-invitro-cold-1..3 all C02). They may be re-injections of one preparation or separate preparations.
- The article says "three replicates of each sample" for the MPK6 in vitro assays and does not call them biological or describe the preparation design. It gives no n for the in vivo ABA and low-K comparisons. So distinct biological sample names cannot be justified, and collapsing them to technical replicates cannot be justified either.
- SI Appendix and Datasets were not read: pnas.org returned 403, the PMC file link served a browser challenge, and Europe PMC supplementaryFiles failed (server error). None was worked around.

## Other points for whoever unblocks it
- CDPK11-invitro-ABA-*: deposited raw files were acquired as ABA samples (050717), but the article and the deposited search (files 051017-...-flg22-CDPK11) describe flg22.
- CRLK2-invitro-con-*: acquisition names say "CRLK2-invitro-mutant".
- Con-Man-invivo: raw files are 062516-WT-Man, the deposited search is of 062616-Dec-Man files.
- Con-Cold/Flg22/H2O2-invivo are fractions of the stress-treated samples (acquisition names cold, bacteria, hypoxia), not controls.

To unblock: the SI Appendix methods, or an author statement of what the three runs per condition are.

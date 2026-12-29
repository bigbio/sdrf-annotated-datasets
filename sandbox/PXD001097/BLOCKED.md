# PXD001097 annotation blocked

PXD001097 (B. subtilis Totarol LC-MS/MS, 15 RAW fractions, iTRAQ 4-plex) has a complete fraction-to-search map but no treatment-to-channel key.

- All 15 PRIDE RAW fractions reconcile to `MultiConsensus.pep.xml` `msms_run_summary` entries.
- Fraction 14 search basename is `IITB_B_sub_cur_14-01.msf` vs deposited `IITB_B_sub_cur_14.raw`.
- The export confirms iTRAQ peptide modifications. Original search paths contain `Totarol` while filenames contain `cur`; those strings do not assign treatments to reporter channels.

**Evidence checked:** PRIDE project/files JSON; deposited MultiConsensus.pep.xml; campaign note at https://github.com/thanadol-git/NordicSDRF/blob/codex/india-lowest-20/results/india/sandbox/PXD001097/README.md

**To unblock:** a reporter-channel (114–117) to Totarol/control (or curcumin) mapping from the paper supplement, search metadata, or the authors.

# PXD033662 - BLOCKED

Reason: No source read states which TMT channel holds which sample. The record gives three control and three salt-treated repeats but no channel assignment, and the deposited MaxQuant evidence table has signal in nine reporter channels, labelled only by index.
Unblock: The submitter provides the channel-to-sample table (all 10 TMT channels, with treatment and biological replicate) for the proteome and crotonylation experiments, explains the three further channels with signal, and deposits QE08261.raw. A curator with access to the full article and supplement (10.1093/jxb/erad006) could check whether they state the map.

## Checked
- PRIDE project record and file list: 15 raw files and evidence.txt; no design, sample or parameter file.
- evidence.txt: proteome runs QE08258-QE08271 (fractions 29-42); crotonylation runs QE08272 and QE08272-2.
  Run QE08261 (proteome fraction 32) is in the table but its raw file is not in the deposit.
  Reporter indices 0-6, 8 and 9 (zero-based) carry signal; index 7 is near empty. No channel names.
- Record inconsistencies: sample protocol says TMT10plex, data processing says TMT-6-plex; protocol says eight
  fractions, the evidence table has 14 proteome fractions.
- Article: abstract only at Europe PMC; its supplementary files request returned 404; the publisher article page
  and PDF returned 403 (not bypassed); figshare search by DOI returned nothing.

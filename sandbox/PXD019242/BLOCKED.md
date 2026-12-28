# PXD019242: BLOCKED

Reason: no-channel-map. The deposit is one TMT experiment (wp-esf_107, 24 raw files). The publication's treatment table lists for wp107 four degraders (SK-3-91, SB1-G-187, DB0646, WH-10417-099; MOLT-4, 1 uM, 5 h, 2 biological replicates each), and its methods give triplicate DMSO controls. No source read says which TMT reporter channel holds which treatment or replicate.

Unblock: the submitter or lab supplies the TMT channel to sample table for wp-esf_107 (plex type, channel, compound or DMSO, biological replicate).

## What was checked
- PRIDE project record and file list: 24 RAW files and one pep.xml; no sample or channel table.
- PMC author manuscript text (PMC10294644): key resources table maps wp-esf_107 to PXD019242; methods describe 10-, 11- and 16-plex experiments without channel assignments.
- Publisher supplement Table S1 (mmc3), treatments sheets: compound, cell type, dose, time and replicate count; no channels. Other supplementary spreadsheets searched for the experiment identifier give per-treatment results only.
- pep.xml, Proteome Discoverer 2.2 workflow header: search settings only. A partial read (about 180 MB of 310 MB; the transfer was cut off) showed no sample or channel labels in the strings searched.
- Raw file header: not read (the server returned an empty reply).

## Notes for a later annotation
- Do not assume 11-plex channel order from the count of 3 DMSO plus 4 x 2 treatments.
- Search header: Trypsin, 2 missed cleavages, Sequest HT precursor 10 ppm and fragment 0.6 Da (the methods say 20 ppm); fixed TMT6plex (K, peptide N-term) and carbamidomethyl (C); variable oxidation (M), deamidation (N,Q), phospho (S,T,Y), protein N-terminal acetyl, Met-loss and Met-loss+acetyl. The methods also describe a Lys-C digestion step.
- The pep.xml header's input file list names 18 runs (esf_2399 to esf_2416, with esf_2412 under a timestamped name), while the deposit has 24 RAW files (esf_2393 to esf_2416). The role of esf_2393 to esf_2398 also needs confirming.

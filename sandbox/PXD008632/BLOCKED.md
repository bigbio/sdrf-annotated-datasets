# PXD008632 BLOCKED: TMT10 channel-to-sample map cannot be established

## Reason
The deposit is one TMT10 run (3874_F1_R1_P79279A01_TMT10.raw.gz) plus one Mascot result (F199772.dat). No source read says which condition is in which reporter channel, which channels are used, or what the channels beyond the described conditions hold.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD008632 . The protocol mentions calyculin A, pervanadate and combinations, "different conditions (concentrations of inhibitor)", and TMT labelling, with no map.
- Paper (PMC5871718, https://doi.org/10.1016/j.cell.2018.02.030): Jurkat cells exposed to calyculin A (50 nM) and sodium orthovanadate (30 uM) for 30 min. Figure S5B shows kinobeads ZAP70 abundance for four conditions (vehicle, calyculin A, vanadate, both), with no channel assignment and no replicate statement.
- Supplement (Europe PMC supplementaryFiles for PMC5871718): mmc1, mmc3, mmc4, mmc6 spreadsheets and mmc2, mmc5 PDFs searched; no channel table.
- F199772.dat parameter, header and text sections: QUANTITATION is empty and no sample names appear. Fixed TMT6plex (K); variable TMT6plex (N-term).
- Raw file header and embedded instrument method (first 6 MB of the gzip): no sample or channel information.
- sdrf-tools channel-evidence: failed twice with a Europe PMC HTTP 500, so the sources above were read directly.

## What would unblock it
The submitters' label table for run 3874 (channel, stimulation condition, replicate, and the contents of any empty or reference channels).

Note: the paper says sodium orthovanadate where the PRIDE protocol says pervanadate.

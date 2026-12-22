# PXD025834 / IPX0003029000 - BLOCKED

**Project:** Transcriptome and iTRAQ proteomic analysis of the anti-*Candida albicans* action of trichoderma acid (TA).
**Subproject IPX0003029001:** *Candida albicans*, Q Exactive Plus, 8-plex iTRAQ.

## What the deposit contains
- Nine RAW runs `GDP2063-1.raw` ... `GDP2063-9.raw`, plus per-run `.mgf` files, `marker.txt`, `index.html`.
- Protocol: CK, TA-4 and TA-8 samples were labelled with "iTRAQ tags with different molecular weights", pooled, and analysed by LC-MS/MS; 8-plex kit.

## Why no SDRF is proposed
The protocol says the three samples (CK, TA-4, TA-8) were labelled with different iTRAQ tags but never says which channel (113-121) corresponds to CK, TA-4 or TA-8. The nine RAW runs are evidently fractions of one labelled pool, but no channel table, plex assignment or fraction-to-run relation is deposited, and the `.mgf`/index files carry no sample names.

An SDRF needs one row per (sample, iTRAQ channel) with `comment[label]`. With three conditions, eight possible channels and no map, any assignment would be fabricated.

## What would unblock it
The iTRAQ channel map: channel -> (CK / TA-4 / TA-8), plex size/kit, and confirmation that GDP2063-1..9 are fractions of that single pooled experiment.

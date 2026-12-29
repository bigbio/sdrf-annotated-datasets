
No SDRF built: the TMT6plex channel-to-sample map is not available.

- Study: SW620 mitotic phosphoproteome, DMSO-treated vs UMK57-adapted, 3 biological repeats (PMID 39970043, doi 10.1016/j.celrep.2025.115317).
- Deposit: 13 raw + 13 mzXML. Raw headers: Orbitrap Lumos, "tc_s585_F1".."F12" (g04406-g04417) and a second "tc_s585_F1" injection (g04418), method 180min_TMT6-PHOS. One TMT6plex set, 12 fractions.
- Missing: which of TMT126-131 carries which DMSO/UMK57 replicate.
- Tried: full text (PMC11962599; no channel statement), PRIDE record and file list (no design file), raw headers, `sdrf-tools channel-evidence` (no channel statement in paper or record). Supplements NIHMS2060959-supplement-2..4.xlsx (the likely source of channel headers) could not be read: Europe PMC supplementaryFiles returned HTTP 500 four times; the publisher and europepmc.org hosts are not allowed here.
- Would unblock: those supplementary tables (column headers), or the authors' channel list.

Recheck: supplements 2-4 and the full text were read from the PMC open-access bucket. SiteQuant columns name A1..A6 (replicate 1-3, control or drug treatment) but give no TMT reporter mass for A1..A6; the paper states none. Still blocked (same finding as sibling PXD058821).

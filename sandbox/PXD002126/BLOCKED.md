# PXD002126: BLOCKED

Reason: no-channel-map. No source read says which sample iTRAQ channels 115 and 116 hold, or what any channel holds in the leaf sets. The paper names only 114 (control roots) and 117 (iron-deficient roots); the exported ratios (115/114, 116/114, 117/115, 117/116) do not fit that sentence as the +Fe/-Fe pair of one genotype.

Unblock: the submitters (or the paper's supplementary tables) state channel to genotype (Col-0, rglg1 rglg2) and iron supply (+Fe, -Fe) for each of the six iTRAQ sets.

## What was checked
- PRIDE record and full file list (18 files; no .raw, only mzML.gz inside six *_raw.zip archives).
- Zip central directories: 280 members (Root Bio1 60, Bio2 54, Bio3 54; Leaves Bio1 44, Bio2 39, Bio3 29), see PXD002126.run_inventory.tsv.
- Full text of the paper (PMID 26253232, PMC4597148).
- Samples of Root/Leaves prot.xml and pep.xml: search parameters and quantification method (no channel names).
- Supplement: not obtained (PMC returned an HTML page, publisher 403, Europe PMC not open access).
- Not read: .msf files.

## Also to confirm when unblocking
- Deposit Bio2/Bio3 files carry internal names Bio3 and (leaves) Bio3x.
- Technical repeat structure (paper says two; root file suffixes go higher).

No SDRF draft was written.

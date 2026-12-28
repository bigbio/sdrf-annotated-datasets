# PXD084771: blocked

Reason: no-sample-map. No public source read assigns the 30 raw files to bait or control, infection state or biological replicate. The number of runs (15 per batch) also does not match the published design (GFP control plus GFP-DstA, -DstB, -DstC in triplicate).

Unblock: the submitter supplies, for each raw file of batches pl25063 and pl26068, the construct, strain, infection state and time point and biological replicate, and explains the three additional runs per batch and the second batch.

Checked:
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD084771 (30 raw, 2 mzML, 2 mzid; no design or sample file).
- Preprint full text and supplementary PDF (Europe PMC PPR1250687, doi:10.64898/2026.06.09.729547): pull-down at 1 hpi from infected knockout cells expressing GFP-DstA/B/C, three biological replicates per bait, GFP control; no run names.
- Header ranges of three raw files: run identifiers only (for example pl25063_JT_01); no bait names.
- Deposited mzid files: PSMs carry F1-F15 labels, not raw file names. Bait peptides suggest groups of three, but this is inference from the results, the F-label to raw file link is not deposited, and one group of three is unexplained.
- Europe PMC, Crossref and DataCite searches: no other publication or design table found.

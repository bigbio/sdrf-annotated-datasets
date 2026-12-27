# PXD015930: BLOCKED

No SDRF, evidence manifest or provenance record was written.

## Reasons

1. **The channel-to-sample map cannot be established.** The deposit is an iTRAQ 8plex experiment. The run1 search export reports seven channels (113-119), labelled only "Sample" (113-118) and "Control" (119). No channel is assigned to a cultivar (LCP 85-384, ROC20), time point (0 or 48 h after inoculation) or biological replicate in the PRIDE record, the article, its supplementary tables and figures, or the export. A second run folder (run2) exists, and nothing read says which samples it holds.
2. **The deposited search does not match the linked article.** The article (PMID 31947808) reports protein identifiers from a unigene set with the dominant prefix Cluster-4871 (database P101SC18020747-01). The deposited run1 peptide export contains no Cluster-4871 identifier (dominant prefix Cluster-13677). Of 284 identifiers in supplementary tables S2, S3 and S5, none occurs among the 8736 master-protein accessions of the run1 export. The deposited data may come from another analysis or experiment; the article's design (12 samples) therefore cannot be transferred to these files without confirmation.

## What would unblock it

From the submitters or corresponding author:

- the sample (cultivar, treatment, time point, biological replicate, pool or reference) in each iTRAQ channel of run1 and run2, including what channel 119 and channel 121 hold;
- confirmation that these raw files are the ones behind the article, or the correct deposit, and the search database used;
- preferably, unpacked raw files or a complete file list (the two tar.gz archives hide the run files).

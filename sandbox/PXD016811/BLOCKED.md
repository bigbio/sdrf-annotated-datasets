# PXD016811: BLOCKED

## Reason
The TMT 6-plex channel-to-sample map is not stated in any source that could be read. A SDRF needs one row per
run and channel, so no SDRF was written. None of the 2 raw runs is annotated.

What is known: three S. coelicolor strains (M145 wild type, scr5239 deletion, scr5239 overexpression) were labelled
with TMT 6-plex and pooled (paper Methods and Figure 1A). The result table columns (Delta1+Delta2, WT1+WT2, +1+2)
indicate two samples per strain. No source says which of TMT126 to TMT131 carries which of the six samples.

## What would unblock it
Either of the following:
1. The channel assignment (TMT126, 127, 128, 129, 130, 131 to WT1, WT2, delta1, delta2, +1, +2) from the authors or
   the facility that ran the samples, or a Proteome Discoverer file (.msf) or export with named channels.
2. The doctoral thesis "Die Rolle der kleinen RNA scr5239 in Streptomyces coelicolor"
   (https://tuprints.ulb.tu-darmstadt.de/17527/, doi:10.26083/tuprints-00017527), if it gives the assignment.
   The repository returned an "Access Denied" page to the automated request and no other route was tried.
   A person can open it in a browser. Its content has not been read, so it is not known whether it has the map.

Whether the two samples of each strain are independent biological replicates also needs to be confirmed.

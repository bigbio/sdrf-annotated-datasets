# PXD052594 BLOCKED

Reason: failed-review. The second independent review failed all three SDRFs: `characteristics[biological replicate]` holds mouse numbers instead of restarting within each factor value group.

Unblock: A curator renumbers biological replicates within each group (DIA groups of 13/6/4, DDA 13/10, phospho 5/5), keeping one number per source name, updates the manifests and has the files reviewed again.

Details
- File, mouse, group, cluster and modification assignments were found supported.
- First review failed on the missing per-mouse radiomic response cluster; it was added.
- Minor: the 60 mg/kg dose is not in the SDRF; the supplement gives strain C57BL/6J-Rj; the phospho main search auto-optimised the fragment tolerance to 15 ppm.

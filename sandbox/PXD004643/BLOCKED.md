# PXD004643: not ready for datasets/

Sample identity unresolved.

## Latest review of PXD004643 (FAIL)
The WT pool pairing and lysate assignment rest on inference from sample numbers, so the accession is blocked; replicate numbering is also wrong for the sham group and IP/IgG/lysate preparations are encoded as technical replicates.

- **important** (source name / characteristics[biological replicate] of all WT_pool1-4 rows (8 IP/IgG runs and Lysate_WT_33, Lysate_WT_62)): Pool membership is inferred from consecutive sample numbers. MaxQuant experiment names keep the raw numbers (WT_1, IgG_2, ...) and give no pairing; numbering 1-62 matches 54 sham/TAC mice plus 8 WT mice, so the numbers look like per-mouse IDs, which leaves the pool each number stands for open. BLOCKED unless the authors supply the mapping.
- **important** (characteristics[biological replicate] on the S2_, S4_, S6_ and S8_ rows): Numbering restarts at each sampling time while factor value[sample group] is sham for all 24 mice, so four different mice share each number 1-6. Number 1..24 within sham.
- **important** (comment[technical replicate] values 2 and 3 (IgG runs and lysate runs)): Anti-PP1c IP, IgG control IP and total lysate are different preparations, not repeated measurements; the column is used as a row discriminator. Do not number them as technical replicates of one another.
- **important** (evidence.json claim c30 (comment[fragment mass tolerance])): Conflict filed under rule "acquisition"; a mass tolerance is a search setting (rule "search").


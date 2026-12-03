# BLOCKED: IPX0004202000 (PXD032248) — TMT channel map missing

No SDRF is provided. The dataset contains two TMT experiments (MS210187 and MS210339), each deposited
as 12 fractions of a TMT pool. A TMT SDRF needs one row per (sample, channel), so the channel→sample map
is required.

Evidence exhausted:

- Paper (PMID 35409343, DOI 10.3390/ijms23073983) states TMT 10-plex and Proteome Discoverer 2.3 but
  gives no channel assignment and no replicate count.
- `Annotation.xlsx` in the deposit is a 0-byte file (HTTP Content-Length 0).
- The two `.msf` files expose reporter channels but no experiment names; no `mqpar.xml` or PD study
  design is deposited.
- iProX protocol says "TMT 9 plex" (conflicting with the paper's 10-plex) and gives search parameters
  only; `otherinfo`/`subinfo` fields are empty.
- Europe PMC/data-availability search found no supplementary design table.

Assigning channels to A549/H1299 siCtrl/siCCT3 samples would be fabrication.

## Unblock

A submitter channel map (PD study design or sample sheet: 126/127N/… → cell line + condition + replicate).

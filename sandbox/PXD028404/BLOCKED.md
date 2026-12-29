# PXD028404: partial block (DOK1 AP-MS analysis only)

Blocked runs (6): 2019-05-28-IP-PM-WTDOK-1..3.raw and 2019-05-28-IP-PM-CSDADOK-1..3.raw.
The other 18 runs are annotated in PXD028404-ip, -global and -dephos.

Reason: it cannot be established whether the three runs per arm are biological replicates,
so source names and replicate numbers cannot be assigned.

- The statement that experiments were performed three times (PRIDE data processing protocol;
  paper, Experimental Design and Statistical Analysis) refers to three experiments: trapping IP,
  global phosphoproteomics and dephosphorylation assay. It does not cover DOK1 AP-MS.
- Supplementary Table S11 labels abundances "Control, WT, WT1..3" and "Sample, CSDA, CSDA1..3".
  These are analysis labels; they do not say whether the runs are separate cultures or re-injections.
- The raw sequence rows place the six runs in six different vials (WT 1-3 in B01-B03, CSDA 1-3 in
  B04-B06). They are therefore not re-injections, but whether they are biological or preparation
  replicates is unknown.
- A complete DOK1 AP-MS sample preparation is missing. The Results describe co-expression of
  FLAG-SHP2 and HA-DOK1 (lipofectamine 3000), and the folder of the raw files' instrument method is
  named IP-PM-phospho; the bait used for the MS samples, stimulation and digestion are not given.

Searched: paper (NCBI BioC author manuscript), supporting PDF and XLSX (figshare), PRIDE record,
the DOK1 mzid (six input files, trypsin), run headers, raw file headers, and one web search.

Would unblock: a statement from the authors (or a deposited design file or study definition) saying
what the DOK1 replicates 1-3 are, ideally with the AP-MS preparation protocol.

## State of the partial files

- `PXD028404-dephos.sdrf.tsv` passed independent review.
- `PXD028404-ip.sdrf.tsv` and `-global.sdrf.tsv` failed a second review on the evidence manifest only;
  no wrong SDRF cell was found. Claim c15 marks the paper-versus-raw-files replicate conflict as
  `resolved`; it must be `unresolved`, with an `uncertainties` entry for
  `characteristics[biological replicate]`, followed by a new independent review.
- IP and global: the three runs per arm are repeat injections of one vial (technical replicates),
  so these files hold no biological replication.

Before promotion to `datasets/`: apply the c15 fix, and settle the six DOK1 runs.

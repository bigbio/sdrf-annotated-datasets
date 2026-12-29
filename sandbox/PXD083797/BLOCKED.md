# PXD083797 annotation blocked (per-run condition not public)

PXD083797 has three label-free DDA runs of T3M-4 pancreatic cancer cells (Cellosaurus CVCL_4056), acquired on an Orbitrap Exploris 480. The PRIDE description and data processing protocol describe a comparison: FUT3 knockdown versus control, using fold-change and P-value cutoffs. The runs also involve a FUT3 co-immunoprecipitation, possibly with an IgG control.

**Why it is blocked.** No public source says which run (183, 184, 185) belongs to which condition:
- No publication is linked to the PRIDE record.
- The file names carry only facility IDs.
- The raw headers give only autosampler vial positions (C1–C3), with no sample names.
- The Proteome Discoverer exports label each file only as "Sample" (S1–S3).

Inferring the conditions from protein abundances in the results would be circular. Without a run-to-condition map, the SDRF would present the runs as replicates of a single condition, so it cannot go into `datasets/`.

**Already verified, for a future SDRF:**
- **Label free, not TMT** (PRIDE says TMT):
  - the method file is `LFQ\lfq_30min_25cm_20200601.meth`;
  - the PD exports have one label-free abundance per file and no TMT modification;
  - TMT reporter ions are at background in the raw MS2.
- **Instrument:** Orbitrap Exploris 480 (MS:1003028) from all three raw headers (PRIDE says Q Exactive HF). HCD at 30 NCE, MS1 350–1500 m/z, Orbitrap MS2.
- **Enzyme:** trypsin, inferred from the C-terminal K/R dominance of y1 ions; PRIDE says only "enzymatic digestion".
- **Modifications** (from the PD exports): Carbamidomethyl C (fixed or variable is not recorded), Oxidation M, and Met-loss at the protein N-term.
- **Cell line:** T3M-4 from Cellosaurus: male, 64Y, Japanese ancestry, pancreatic ductal adenocarcinoma, lymph-node metastasis.

**To unblock:** an author-provided or published mapping of runs 183, 184 and 185 to FUT3 knockdown, control and IgG (if present). Also confirm the digestion enzyme and whether carbamidomethyl (C) was searched as a fixed or variable modification, since both are currently inferred or unrecorded.

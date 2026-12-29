# PXD049995: BLOCKED

## Reason
The sample identity of 7 of the 16 deposited raw files cannot be established from the PRIDE record, the paper, its supplements, the deposited search outputs or the raw-file headers:

- Seq81197_QE2.raw, Seq81198_QE2.raw, Seq81199_QE2.raw, Seq81200_QE2.raw: in no search output, table or text.
- Seq71388_HF.raw, Seq71389_HF.raw: named only "R3 Rajan" and "R4 Rajan" in the deposited MaxQuant summary; bait and control status are not stated.
- Seq87377_HFX.raw: no search summary lists it; a result file name suggests it is "Tb23 BirA 150mM R5" or "R6", but not which.

Also unresolved: whether the two wild-type samples of the dimethyl runs are separate cultures. Their biological replicate is `not available`, so `PXD049995-dimethyl.sdrf.tsv` does not pass `validate-sdrf`.

## Partial files (9 of 16 raw files)
- PXD049995-rapid-wholecell: Seq88495, 88496, 88499, 88500
- PXD049995-rapid-nuclear: Seq81017, 81018, 81019
- PXD049995-dimethyl: Seq76475, 76476

Each has .sdrf.tsv, .evidence.json, .provenance.json and .report.md. They have not been independently reviewed.

## What would unblock
A run-to-sample list from the submitters (Michaeli lab or Smoler Proteomics Center) for Seq71388, 71389, 81197-81200 and 87377, or the search output (summary.txt or msf study definition) covering those runs.

# PXD082012: blocked, sample-to-file map not established

Competitive activity-based protein profiling and shotgun proteomics of lipase inhibitors in mouse
primary hepatocytes, mouse liver, mouse bone-marrow-derived macrophages and human LX-2 hepatic
stellate cells (PRIDE, published 2026-12-21, no linked publication). timsTOF HT, DIA-PASEF with some
DDA-PASEF, N-ethylmaleimide alkylation.

## What is missing

The deposit's `RAW.zip` holds 321 Bruker `.d` runs. Many are named only by a sample code, and no
source read gives the key from code to treatment, probe and replicate:

| runs | names | unknown |
|---|---|---|
| hepatocyte cABPP | `SH207_1` ... `SH207_48` | inhibitor, probe, replicate |
| macrophage cABPP (part) | `SH207_49` ... `SH207_64` | inhibitor, probe, replicate |
| liver cABPP | `SH235_<1-6><A-E,G-K>` | what the number and the letter stand for |
| liver shotgun | `SH236_<1-6><G-K>` | what the number and the letter stand for |

Other runs carry readable names (`Liver_DMSO_DNP_1`, `LX2_noDNP_NG497_2`, `A+1`, `Hep_L2_3`), but
several of those use one-letter treatment codes (A, C, H, M, L1, L2) without a stated legend.

## What was tried

- PRIDE project record and file list. It names the inhibitors and replicate numbers per model only.
- Europe PMC search for the accession and the study's key terms: no publication or preprint found
  (the Crossref API was not reachable from this session).
- ZIP central directories of `RAW.zip`, `SEARCH.zip`, `QUANT.zip` and `FASTA.zip`.
- The DIA-NN logs and manifests and the FragPipe manifest and experiment annotation in `SEARCH.zip`:
  they list run files, with no group or condition per code (the FragPipe annotation repeats the file
  names as conditions). No sample sheet was seen in the archive listings.
- `SampleInfo.xml` of five runs (SH207_1, SH207_49, SH235_1A, SH235_2D, SH236_1G): the sample ID is
  the code itself and the description is empty.
- The submitter's deposited `SDRF.xlsx` was **not opened**: the sdrf-annotate skill does not allow a
  deposited SDRF as evidence.

## What would unblock it

One of:

1. A sample table from the authors (code to model, inhibitor, probe, biological replicate), or the
   publication or preprint with that table.
2. A maintainer's decision that the submitter's `SDRF.xlsx` may be used as the authors' sample sheet.
   Its content has not been checked, so it is unknown whether it resolves the codes.

## Other points to settle at annotation time

- The search logs also list six runs `SH235_<n>F` that are not in `RAW.zip`.
- The protocol says six liver biological replicates, while the `G03_Liver` runs are numbered 1 to 8.
- The data files are folders inside one ZIP archive of about 1.5 TB.

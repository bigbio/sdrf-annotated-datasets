# PXD027601: BLOCKED

`PXD027601` is in `sandbox/PXD027601/` because no public source says which sample is which. The SDRF is a draft and not ready for `datasets/`.

## Why it is blocked

1. **Sample assignment.** The deposit has six samples, XX21 to XX26. The paper compares 786-O cells with TCOF1 siRNA against cells with a control siRNA. No source says which of the six samples belong to which group.
   - `mqpar.xml` has only the experiment names B1 to B6.
   - Supplementary Table S4 has only the p value and the fold change (siTCOF1/siControl) per protein. It has no values per sample.
   - The deposit has no protein table.
2. **Organism.** The sources disagree.
   - Rat: the PRIDE record, the FASTA file in `mqpar.xml`, and the folder name `Rat` in the raw file paths of `mqpar.xml`.
   - Human: the paper (786-O cells) and the human protein accessions in Supplementary Table S4.
   - It is possible that the deposited runs are not the runs of the paper. No source confirms this.

The draft has `not available` for the organism, the cell line, the treatment, the biological replicate and the related columns. No value was guessed.

## What is known

- 12 runs: six samples, each as one Lys-C digest (`_L_`) and one trypsin digest (`_T_`) of MED-FASP. `mqpar.xml` assigns the enzyme to each file. In the draft, the two digests are fractions 1 and 2.
- Instrument: Orbitrap Exploris 480 in all 12 raw file headers. The PRIDE record and the paper say Q Exactive HF.
- Acquisition from the raw file headers: DDA, HCD with 30 NCE, MS1 300 to 1650 m/z.
- Label-free search with MaxQuant 1.5.3.14. The variable modifications are Oxidation (M) and Acetyl (protein N-term).
- `mqpar.xml` has no fixed modification, and the paper does not name an alkylation reagent. The draft leaves the modifications out.

## What would unblock it

- From the authors: the sample list for XX21 to XX26 (group and replicate), the organism, and a confirmation that these are the runs of the paper.

If you have this information, please take over this project. The draft is not a claim.

## Sources

- PRIDE record PXD027601, `mqpar.xml` and the raw file headers of the deposit
- Paper: doi:10.1186/s12964-026-02796-1 (PMC13107843), with its supplementary files

## Files

- `PXD027601.sdrf.tsv`: draft, 12 rows, one per run
- `BLOCKED.md`: this note

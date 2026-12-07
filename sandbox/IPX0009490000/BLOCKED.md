# PXD054945 / IPX0009490000 - BLOCKED

**Project:** Chlorogenic acid compounds from sweetpotato leaves facilitate megakaryocyte differentiation and thrombocytopoiesis via PI3K/AKT.
**Subproject IPX0009490001:** *Mus musculus*, timsTOF Pro, label-free.

## What the deposit contains
- Twelve Bruker `.d.zip` runs in four groups of three: `Gg25ZY_H1_1/2/3`, `Gg25ZY_L1_1/2/3`, `Gg25ZY_M1_1/2/3`, `Gg25ZY_N1_1/2/3`.
- `mqpar.xml` (MaxQuant parameters: CAM fixed, Ox M + Acetyl N-term variable, 10 ppm main / 20 ppm first, match-between-runs).
- The subproject text is only the title; no treatment definitions, doses, timepoints or sample sheet.

## Why no SDRF is proposed
The four group codes (H1, L1, M1, N1) are never defined. It is not stated whether H/M/L are high/medium/low chlorogenic-acid doses and N the normal/vehicle control, or something else, nor what the "1" means, nor the treatment duration. Run names carry only these codes.

An SDRF would need a defensible factor value per run. Assigning H/M/L/N to high/medium/low/normal would be a guess; the biological variable of the study cannot be reconstructed from the deposit.

## What would unblock it
A sample sheet defining H1/L1/M1/N1 (treatment, dose, control), the number of biological replicates, and the cell/tissue source.

# PXD058138: phosphopeptide SDRF blocked

Scope: PXD058138-phospho.sdrf.tsv only. PXD058138-global.sdrf.tsv passed independent review and is not affected.

## Reason
comment[fraction identifier] (synaptosome 1-17, synaptic junction 1-9) is numbered in file-name order, and the public evidence does not support it.

- The paper reports 10 manually collected phosphopeptide fractions (Methods) or 8-14 (Results); the synaptosome search lists 18 runs, 17 of them annotated as synaptosome.
- In the deposited SAW_SS_phospho.msf (rank 1, Percolator q<=0.01, unique sequences) runs numbered far apart share many identifications (Jaccard): Orbitrap04465/04467 0.48, 04454/04467 0.43, 04454/04465 0.36, 04597/04598 0.39. Orbitrap04455 is not among the five runs closest to 04454.
- This fits repeat injections or repeated fractions, but does not establish which runs belong together. No deposited file or supplement gives a run-to-fraction list.

The SDRF is kept unchanged for sandbox/PXD058138/. Its fraction identifiers are placeholders and must not be read as a fractionation order.

## What would unblock it
An author-supplied list for every phosphopeptide mzML: fraction number, and whether it is a repeat injection or repeated fraction. Also worth asking:

- Is Orbitrap04595 a synaptic junction fraction, a wash or carry-over? It was searched with the synaptosome runs but shows only synaptic junction reporter channels.
- What does Orbitrap04460 (ion-trap MS2, no usable reporter ions) contain?

After the numbering is corrected, the file needs a new independent review.

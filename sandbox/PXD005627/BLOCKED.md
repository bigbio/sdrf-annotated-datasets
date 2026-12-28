# PXD005627 - BLOCKED

[PRIDE record](https://www.ebi.ac.uk/pride/archive/projects/PXD005627)

Reason: spec-limitation. sdrf-tools rules reports a label blocker on the six non-SILAC files because the project-level PRIDE record declares SILAC, although those searches use one channel and the publication applies SILAC only to three experiments.

Unblock: A curator accepts the label-free files despite the project-level declaration, then runs the independent review of all nine files.

The draft SDRFs with their evidence manifests and provenance records are in this folder. They have not been independently reviewed.

## Unresolved sample relationships in the SILAC files

To be confirmed by the authors; no public sample or design table states them.

- Every SILAC raw header gives an original acquisition name with an experiment letter (histones: Exp#C and Exp#D in both knockout studies; PARP-1 immunoprecipitation: A and B). Source names and biological replicate numbers follow these letters. No source defines the letter.
- Histone files: whether runs with the same letter on different acquisition dates come from one culture pair, and so are technical replicates.
- PARP-1 immunoprecipitation: whether the untreated (_Ctl/_Ctrl) and Nudix16-treated (_NUDIX) runs of one letter come from one culture pair, as the shared biological replicate number assumes. The paper does not describe Nudix16 treatment for this experiment. The two conditions have separate source names.

# PXD059083 sandbox annotation

Twenty SDRF rows map the 10 deposited RAW files to two dimethyl-labeled RNA-pulldown channels each. The 2023-02-10 acquisitions cover GGACU, UUAUU (ARE) and TNF 3′UTR probes; the 2023-06-06 acquisitions cover UUAUU (ARE) and TNF 3′UTR. For each probe, the forward run pairs light control with medium m6A, and the reverse run swaps the labels. The paper describes these as two technical replicates. The lysate is pooled from nine healthy human T-cell donors, so donor age, sex and individual source IDs are unavailable.

The builder bundled with sdrf-tools recognizes TMT, iTRAQ and SILAC channels but omits the valid PRIDE DIMETHYL0 and DIMETHYL4 channel terms. This file was generated from the source tables using the same builder with its channel-recognition regex extended in memory to those two terms; the builder source was not modified. Official SDRF validation passes.

Sources: [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD059083), [publication](https://www.nature.com/articles/s41467-025-67762-w).

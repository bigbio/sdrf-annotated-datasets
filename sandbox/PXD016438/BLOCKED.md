# PXD016438: blocked

**Reason:** `contradicting-evidence`. It is not settled which SILAC channel is the mutant in replicates B1 to B3.

- Text and Figure 1 of the paper ([PMC7746239](https://pmc.ncbi.nlm.nih.gov/articles/PMC7746239/)): the *haloAJ* control is Lys-8 (heavy), the *htlAB42* mutant Lys-0 (light). `PXD016438.sdrf.tsv` follows this.
- Tables 1 and 2 of the paper: proteins with negative log2 H/L are called downregulated in the mutant. That fits only if the mutant is heavy.
- A test of the deposited data against the *haloAJ*/*haloAJ* lane leans towards swapped labels but does not prove it. Details are in `limitations` of `PXD016438.evidence.json`.

**To unblock:** the authors state which genotype carried Lys-8 in B1 to B3. If the labels are swapped, exchange `SILAC light` and `SILAC heavy` in `PXD016438.sdrf.tsv` and adjust the source names and `characteristics[silac comparison]`. Then remove `blockers` and move the folder to `datasets/`.

`PXD016438-labelling-control.sdrf.tsv` is not affected, because both of its channels are *haloAJ*. It stays here with the rest of the accession.

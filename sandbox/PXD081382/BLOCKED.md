# PXD081382: not ready for datasets/

The text below is the annotating agent's report.

# PXD081382

Status: BLOCKED. No SDRF built.

Reason: the sample identity of the targeted (PRM) runs cannot be established. PRM files are a separate analysis of co-IP eluates with their own replicate numbering.
- Bruker acquisition folders carry preparation-like IDs: DDA anti-Torch "replicate_3" is E14877_MS; PRM anti-Torch "replicate_1" is E14877_PRM (so the numbering does not match between DDA and PRM); PRM "replicate_2" is E14878_PRM, which no deposited DDA run names.
- DDA replicates 1 and 2 are Thermo Q Exactive HF runs (ABQ_20221022_20671/20672) with no such ID. So it is unknown whether E14878 is one of them or a further preparation; the IgG PRM run is likewise unlinked.
- The record states three DDA and two PRM biological replicates without a mapping. The bioRxiv preprint (10.64898/2026.08.31.748196) could not be read: HTTP 429 on the full text, not retried.

Other finding: PRIDE states Q Exactive HF for the M. pharaonis work, but DDA replicate 3, IgG replicate 2 and all inspected PRM/GST runs are Bruker timsTOF data.

Unblocks: a per-file preparation table from the submitters (or the preprint's methods/supplement).

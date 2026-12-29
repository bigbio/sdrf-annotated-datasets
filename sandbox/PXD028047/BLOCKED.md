# PXD028047: library (DDA) runs

The SWATH runs of this deposit are in `datasets/PXD028047/PXD028047-dia.sdrf.tsv`. This folder holds the
draft for the nine DDA runs that made the spectral libraries. It is valid SDRF, but it failed the
independent review twice.

**Open important finding.** `characteristics[pooled sample]` says `not pooled` for five samples
(`prot_degS`, `prot_wt`, `secr_degS`, `secr_dsbA`, `secr_wt`). The Methods describe five cultures per strain,
and the `.wiff` headers show one vial per strain and material. No source says if a vial holds one culture or a pool.

**To unblock.** Write `not available` in these five cells, correct the matching claim in the evidence
manifest, and review the file again.

**Open minor findings.** See `limitations` in the evidence manifest: the strain of the `degS` samples, the
medium of the proteome library sample, and the number of library injections.

# PXD058830: BLOCKED (no SDRF built)

Deposit: HL-1 cells, Flag-EV vs Flag-MYSM1; interactomics (-I zips) and ubiquitinomics (-U zips). Paper PMC11780537 (Theranostics 2025).

## Why blocked
- EV-U.zip / oeM-U.zip hold raws whose headers name DOX-EV / DOX-OEM, acquired 2023-11-29 on an Orbitrap Astral with a 24 min DDA method.
  The paper and PRIDE describe K-GG enriched samples analysed by DIA with Proteome Discoverer, after H/R injury. Nothing deposited
  shows that these two runs are those samples (no search output for them).
- EV-U-txt / oeM-U-txt are not results of the U raws: they are MaxQuant searches (January 2023) of NC.raw / Mysm1-2.raw
  (the interactome runs; identical MS and MS/MS counts) against a small FASTA.
So the specimen of half of the run files cannot be established.

## What is established (usable once the U files are explained)
- EV-I.zip (original name NC.raw, 2023-01-18) = empty-vector anti-Flag IP; oeM-I.zip (Mysm1-2.raw) = MYSM1 anti-Flag IP.
  Q Exactive HF-X (PRIDE says Q Exactive), DDA 60 min, MaxQuant 2.0.1.0, trypsin/P, Carbamidomethyl fixed, Oxidation and protein N-term acetyl variable.

## Needed to unblock
Submitter confirmation of what DOX-EV / DOX-OEM are (enrichment, treatment).

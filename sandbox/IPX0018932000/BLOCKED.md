# PXD082420 / IPX0018932000 - BLOCKED

**Project:** Qiwei Chanshen Granules inhibit colorectal cancer via PI3K/Akt (multi-omics).
**Subproject IPX0018932004:** HCT116 cells treated with QWCS extract vs control, Orbitrap Astral.

## What the deposit contains
- Six `.d.zip` runs: Control1-3 and QWCS1-3, one per sample.
- A zero-byte zip and XML.
- Protocol: 3 samples per group; protein extraction, digestion, **peptide labeling, peptide fractionation, phosphorylated peptide enrichment** and MS detection.

## Why no SDRF is proposed
The protocol describes peptide labelling, fractionation and phosphopeptide enrichment, but the deposit contains only six single runs (one per sample) and no label/channel information, no fraction identifiers, and no phospho-enrichment sample sheet. It is not stated whether the experiment is label-free or multiplexed, whether the six runs are unfractionated, or what the acquisition method and search settings were. The zero-byte archive also indicates an incomplete deposit.

An SDRF would have to choose label-free vs TMT and DIA vs DDA without evidence. With the protocol's labelling/fractionation language contradicting the six single runs, any choice would misrepresent part of the deposit.

## What would unblock it
Confirmation of the quantification strategy (label-free vs TMT/iTRAQ), acquisition method, whether fractions/phospho-enrichment were performed, and the search parameters.

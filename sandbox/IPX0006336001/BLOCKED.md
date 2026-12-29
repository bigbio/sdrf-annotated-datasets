# PXD041839 / IPX0006336001 - BLOCKED

**Project:** Proteomics of *Staphylococcus aureus* treated with tannic acid (TA) and punicalagin (P).
**Subproject IPX0006336001:** *S. aureus*, Q Exactive HF-X, TMT.

## What the deposit contains
- Ten RAW fractions `Ef24WJ_bjhb1_1..10.raw`, pepXML/protXML, XML.
- Protocol: protein extraction, trypsin digestion, TMT labelling, mixing, C18 pre-fractionation; the study compares TA/P-treated *S. aureus*.

## Why no SDRF is proposed
The subproject is TMT-based and mentions TA and P treatments, but the deposit gives no TMT channel map: it does not state the control/TA/P channel assignment, the number of biological replicates, or how the ten RAW fractions relate to the labelled pool(s). The run names carry only sequential fraction numbers.

An SDRF for TMT needs one row per (sample, channel) with `comment[label]`; with no channel or group table, any assignment would be fabricated.

## What would unblock it
The TMT design: plex size, channel -> (control / TA / P, replicate) map, and confirmation that _1..10 are fractions of the pooled labelled sample.

# PXD040843 / IPX0006091000 - BLOCKED

**Project:** Proteome of Chinese mitten crab (*Eriocheir sinensis*) exosomes.
**Subproject IPX0006091001:** crab hemolymph exosomes, Q Exactive HF-X, TMT.

## What the deposit contains
- Ten RAW files `1.raw` ... `10.raw`, a peptide table `PEP.xlsx` (peptides with TMT6plex modifications), and XML.
- Protocol: exosomes from hemolymph of healthy or *S. eriocheiris*-infected crabs; FASP tryptic digestion; TMT labelling; peptides mixed and fractionated.

## Why no SDRF is proposed
The deposit gives no TMT channel map: it does not state which TMT6plex channels hold healthy versus infected samples, how many biological replicates were multiplexed, or whether the ten RAW files are fractions of one labelled pool. The peptide table contains only sequences/modifications, no sample or channel columns, and the run names are sequential numbers.

An SDRF for TMT needs one row per (sample, channel) with `comment[label]`; with no channel table, any assignment would be fabricated.

## What would unblock it
The TMT design: plex size, channel -> (healthy / infected, biological replicate) map, and confirmation that 1-10.raw are fractions of that pooled labelled sample.

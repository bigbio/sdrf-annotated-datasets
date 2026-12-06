# PXD028214 / IPX0003465000 - BLOCKED

**Project:** Proteomic mechanism of improved acetic acid tolerance induced by flocculation in *Saccharomyces cerevisiae*.
**Subproject IPX0003465001:** SPSC01 (flocculating) vs PLY01 (FLO1 knockout), TripleTOF 5600, TMT.

## What the deposit contains
- Fifteen RAW runs named only `1.raw` ... `15.raw` and one PD `.pdResult`.
- Protocol: cells of SPSC01 or PLY01 harvested at 36 h under 5.0 g/L acetic acid; TMT labelling; `sampleVal=2, replicateVal=3` (two strains, three replicates).

## Why no SDRF is proposed
The experiment is TMT with two strains and three replicates (six samples), but the deposit gives no TMT channel map: it does not state which TMT6plex channels hold SPSC01 and PLY01, nor how the six samples map to the channels. The 15 RAW files are presumably fractions of the labelled pool, but no fraction/run-to-plex relation is stated either. Run names are sequential numbers.

An SDRF for TMT needs one row per (sample, channel) with `comment[label]`; with 15 unlabelled runs and no channel table, any assignment would be fabricated.

## What would unblock it
The TMT design: plex size/kit, channel -> (SPSC01 / PLY01, biological replicate) map, and confirmation that 1-15.raw are fractions of that single pooled experiment.

# PXD035369 / IPX0004712000 - BLOCKED

**Project:** Proteome landscape of human placentas for monochorionic twins with selective intrauterine growth restriction (sIUGR).
**Subproject IPX0004712001:** human placenta, TripleTOF 5600, TMT.

## What the deposit contains
- Twenty RAW fractions in two sets: `taipan_TMT_Group1_HPRP_1..10_20180813` and `taipan_TMT_Group2_HPRP_1..10_20180814`, plus a `search.zip`.
- The subproject text is only "TMT-labeled quantitative proteomic analysis".

## Why no SDRF is proposed
The deposit gives no sample design: it does not state which TMT channels/samples are in Group1 versus Group2, which twin/placenta (sIUGR vs normal co-twin) each channel represents, the number of biological replicates, or whether the two Group sets are two TMT plexes. The run names identify only group/fraction number; the search archive does not supply a channel table in the deposit description.

An SDRF for TMT needs one row per (sample, channel) with `comment[label]`. With no channel or group map, any assignment would be fabricated.

## What would unblock it
The TMT design: plex size(s), channel -> (sIUGR / normal co-twin, replicate) map for Group1 and Group2, and confirmation that HPRP_1-10 are fractions of each plex.

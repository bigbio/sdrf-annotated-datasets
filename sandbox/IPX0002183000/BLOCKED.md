# PXD019013 / IPX0002183000 - BLOCKED

**Project:** iTRAQ proteomic analysis of *Ichthyophthirius multifiliis* with malachite green treatment.
**Subproject IPX0002183001:** *I. multifiliis* tomonts, Q Exactive, 8-plex iTRAQ.

## What the deposit contains
- Nineteen RAW fractions `P085-1.raw` ... `P085-19.raw` (note P085-16 is absent from the file list).
- A peptide xlsx and XML.
- Protocol: eight samples — C1-C3 (control), 3H1-3H3 (3 h malachite green), 0.5H1-0.5H2 (0.5 h) — labelled with iTRAQ 8-plex and pooled; 19 LC fractions.

## Why no SDRF is proposed
The eight samples match an 8-plex design, but the deposit never gives the channel assignment: it does not state which iTRAQ channel (113-121) holds C1 versus 3H1 versus 0.5H1, nor how the 19 fractions map to the pooled labelled sample. The protocol lists samples in order but no channel numbers; the file names are sequential fractions only.

An SDRF needs one row per (sample, channel) with `comment[label]`. With no channel table, any channel assignment would be fabricated.

## What would unblock it
The iTRAQ channel map: channel -> (C1-C3 / 3H1-3H3 / 0.5H1-0.5H2), and confirmation that P085-1..19 are fractions of that single 8-plex pool (including why P085-16 is missing).

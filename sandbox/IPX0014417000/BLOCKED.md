# PXD071288 / IPX0014417000 - BLOCKED

**Project:** *Lycium ruthenicum* polysaccharides and protection against oxaliplatin-induced peripheral neurotoxicity (RAS-RAF-MEK-ERK).
**Subproject IPX0014417001:** *Rattus norvegicus*, Q Exactive HF-X, TMT.

## What the deposit contains
- Ten TMT fractions `HFX1_TMT_X0006250209_F1.raw` ... `_F10.raw`.
- `result.xlsx` (protein table), rat FASTA, XML.
- Protocol describes digestion/desalting and DDA acquisition but never mentions TMT labelling, the plex size, the sample groups, or channel assignments.

## Why no SDRF is proposed
The file names are TMT fractions, but the deposit contains no TMT channel map and no animal/group definitions: it does not state how many rats, which treatment groups (oxaliplatin, polysaccharide, controls), which channels hold which sample, or how the ten fractions relate to the plex. `result.xlsx` is a protein table without channel/sample columns.

An SDRF for TMT needs one row per (sample, channel) with `comment[label]`. With ten unlabelled fractions and no design, any annotation would be fabricated.

## What would unblock it
The animal experiment design (groups, n per group) and the TMT channel -> sample map, plus confirmation that F1-F10 are fractions of that pooled labelled sample.

# PXD056706 / IPX0009867000 - BLOCKED

**Project:** Quantitative proteomic analysis with iTRAQ labeling of leaf tissue of the flat-growth mutant fg-1 and wild type in Chinese cabbage (*Brassica rapa* subsp. *pekinensis*).
**Subproject IPX0009867001:** leaf, Q Exactive, in-solution digestion, 18 high-pH RP fractions.

## What the deposit contains
- Three 18-fraction RAW series: `F8023TQ01_1..18.raw`, `F8023TQ02_1..18.raw`, `F8023TQ03_1..18.raw` (some `F8023TQ02_*` entries are 0-byte duplicates of the same names).
- MaxQuant 1.5.2 output (`txt.zip`, `txt_trans.zip`) with six reporter-intensity channels (0-5), i.e. a 6-plex iTRAQ experiment, and a Chinese-cabbage protein FASTA.
- Protocol: fg-1 mutant and WT lines; no sample sheet and no channel table.

## Why no SDRF is proposed
The deposit does not define the iTRAQ channel-to-sample map: it never states which of the six reporter channels (0-5, i.e. 113-118 or 114-119 depending on the kit) holds WT and which holds fg-1, how many biological/technical replicates are multiplexed, or whether each of TQ01/TQ02/TQ03 is a separate 6-plex experiment. The MaxQuant `evidence.txt`/`proteinGroups.txt` carry only generic `Reporter intensity 0..5` columns, with no experiment/sample names.

An SDRF would need one row per channel per fraction with `comment[label]` and the genotype assignment for every channel. Both are absent; the run names contain no genotype information, and the three TQ series could be replicates, separate plexes, or different tissues.

## What would unblock it
The iTRAQ design: plex size/kit, channel -> (WT / fg-1, biological replicate) map for each of TQ01/TQ02/TQ03, and confirmation of how the three series relate (replicates vs separate experiments).

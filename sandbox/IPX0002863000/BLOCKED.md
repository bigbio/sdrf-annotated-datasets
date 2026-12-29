# PXD024535 / IPX0002863000 - BLOCKED

**Project:** Liver proteomics of hypothyroidism treated with *Atractylodis Macrocephalae* Rhizome (AMR).
**Subproject IPX0002863002:** hypothyroid rats, TripleTOF 5600, iTRAQ 8-plex.

## What the deposit contains
- Ten runs `AMR_itraq1` ... `AMR_itraq10`, each only as `.mzTab` plus `.wiff.scan` (no `.wiff` file is deposited).
- Protocol: PTU-induced hypothyroid rats treated with AMR and five fractions (volatile oil, lactones, atractyloside, oligosaccharide, crude polysaccharide); tryptic peptides labelled with iTRAQ; 10 high-pH RP fractions; ProteinPilot 4.5.

## Why no SDRF is proposed
Two independent blockers:
1. **No channel map.** The study has a control/model plus AMR and five fractions — more conditions than an 8-plex holds — and the deposit never states the iTRAQ channel assignment or how groups/replicates were multiplexed. The ten `AMR_itraqN` runs are fractions, not samples, and carry no group names.
2. **Incomplete raw data.** The actual `.wiff` files are absent; only `.wiff.scan` companions and mzTab results are deposited, so the runs cannot be traced to raw acquisitions.

An SDRF for iTRAQ needs one row per (sample, channel) with `comment[label]`; with no channel table and no raw files, the annotation would be fabricated.

## What would unblock it
The iTRAQ design (plex size, channel -> group/replicate map, how the >8 conditions were split), the group definitions, and the `.wiff` raw files corresponding to each fraction.

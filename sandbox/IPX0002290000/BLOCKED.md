# PXD020061 / IPX0002290000 - BLOCKED

**Project:** Parallel reaction monitoring analysis of target proteins in *Yersinia pestis* (Q Exactive).
**Subproject IPX0002290001:** PRM of AceF, SodA, YopD, YopE, GroEL, TerE, OsmY2.

## What the deposit contains
- Files for culture supernatants and cell pellets at 26 °C and 37 °C: `26B1/2`, `26S1/2`, `37B1/2`, `37S1/2`, each appearing as a base `.raw`, a dated `.raw`, and for some samples a `-PRM.raw`; plus `.msf` search outputs.
- Protocol: in-gel digestion of target-protein bands, PRM with three peptides per target.

## Why no SDRF is proposed
The file set mixes acquisition modes and replicates without a map: some samples have a `-PRM.raw` and a base/dated `.raw`, others only one; the base/dated duplicates are not labelled as technical replicates; and the deposit never states which file is the PRM measurement versus the identification run for each of the 8 samples.

Choosing which files to annotate and how to pair them would be invented.

## What would unblock it
A file-level table: for each sample (26/37 °C x supernatant/pellet, replicate) which `.raw` is the PRM run and which are identification/technical runs.

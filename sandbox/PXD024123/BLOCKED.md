# PXD024123: blocked

Reason: metadata-missing. The 6 bead-control rows (beads, empty_beads) have 3513-6788 human peptide sequences per run, but no source says what was loaded on the beads, so their organism part cannot be established. They are set to "not available", which the curation rules of this repository block.

Unblock: the authors state what the bead controls were incubated with, or a curator decides the organism part (the lung extract is the likely source, but that is an inference).

The draft SDRF (292 rows) is otherwise complete. An independent review checked that all files match the raw list and deposited design and that the clinical values of the 60 patients with table rows match Table S4; its one blocking finding (the organism of the bead controls) was repaired. The repaired version has not been re-reviewed. Related: PXD024113 shares the bead files and records them as "not applicable".

Sources:
- https://www.ebi.ac.uk/pride/archive/projects/PXD024123
- https://europepmc.org/article/PMC/PMC10661358

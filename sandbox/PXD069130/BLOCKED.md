# PXD069130: not ready for datasets/

The text below is the annotating agent's report.

# PXD069130: BLOCKED (not enough public information)

Two Bruker .d folders, each a single RAR archive (MDA-MB-231EV_protein.d.rar, MCF-10AEV_protein.d.rar), plus Proteome_of_EVs.csv. EVs from MDA-MB-231 and MCF-10A conditioned medium (ultracentrifugation).

- Instrument conflict: PRIDE says timsTOF Pro (and the archives hold Bruker .d), Commun Biol 2025 (PMC12855852) Methods say Q Exactive HF / EASY-nLC 1000 and refer to an earlier study for "detailed analytical procedures". Not resolvable from public sources.
- No digestion, acquisition mode (DDA/DIA), label or search settings are stated anywhere (PRIDE protocols hold only LC/MS text; the PRIDE search table shows only carbamidomethylation). Cleavage agent is a required column with no permitted placeholder.
- Replicate design is unknown: the search table columns are "10AEV-2" and "231EV-2", implying other replicates that are not in this deposit; the paper says its 10A EV proteome is PXD069253, yet a 10A EV archive also sits here. Two runs cannot be shown to be the only independent samples.
- Archives are RAR; the .d content was not verifiable (only the first bytes were read).

Unblock: author methods for the EV proteome (digest, mode, instrument, search settings) and the replicate table; clarify relation to PXD069253.
No SDRF was built.

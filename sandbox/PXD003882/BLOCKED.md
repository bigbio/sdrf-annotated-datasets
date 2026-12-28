Reason: no-channel-map. No source states which TMT6plex channel (126-131) holds which sample in any of the three experiments (total proteome, interactome CL/noCL, comparative interactome).
Unblock: The submitter provides the channel-to-sample table (stage, crosslinking, replicate per channel) for each of the three TMT sets.

Checked:
- PRIDE project record and file list: 25 raw files and 4 CSV tables.
- experiments.csv: raw file to experiment and fraction only (complete for all 25 files).
- proteome_peptides.csv, interactome_peptides.csv, comparative_interactome_peptides.csv: columns named by condition and replicate, no reporter masses; column order differs between tables, so it is not used to infer channels.
- Publication full text (PMC4935972), main figure images (Figures 1 and 4 show replicates and pooling but no labels).
- Supplementary information PDF, peer review file, supplementary data spreadsheets (no channel terms or channel columns found).
- The paper states code and data are available from the authors on request; no code or data repository is linked.
- sdrf-tools channel-evidence failed with a Europe PMC read timeout; the sources above were searched manually.

Known for a later annotation:
- Drosophila melanogaster Oregon-R embryos; stages 0-1 h and 4.5-5.5 h.
- Total proteome: 9 fractions; comparative interactome: 8 fractions; interactome: 8 fractions.
- Interactome samples pool both stages: three CL and three noCL.
- LTQ Orbitrap Velos Pro; Lys-C (Methods also mentions trypsin in the PRIDE sample protocol, the supplement and search use Lys-C only); Carbamidomethyl (C) fixed; Oxidation (M) and TMT6plex (K, N-term) variable; 10 ppm / 0.5 Da.

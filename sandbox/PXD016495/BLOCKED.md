# PXD016495 - blocked (TMT set -> culture model not stated)

HCT116 monolayer, proliferative (P-MCTS) and quiescent (Q-MCTS) spheroids, OXPHOS inhibitors, TMT6 (Steinmetz et al.,
ACS Omega 2020, PMID 32715210, DOI 10.1021/acsomega.0c01419, PMC7376893). 276 Thermo RAW files: control set C and
treatment Sets 1-6 at 6 h and 24 h.

Established (authors' SI tables ao0c01419_si_003/004/005; the ratio columns match numerically to the PD channels):
- Set C: 126 Monolayer 6h, 127 P-MCTS 6h, 128 Q-MCTS 6h, 129 Monolayer 24h, 130 P-MCTS 24h, 131 Q-MCTS 24h (all DMSO).
- Sets 1,3,5: 126 DMSO, 127 NTZ 2 uM, 128 NTZ 10, 129 SAL 1, 130 SAL 5, 131 SIMV 2.
- Sets 2,4,6: 126 DMSO, 127 FCCP 2, 128 FCCP 10, 129 OLIGO 0.2, 130 OLIGO 1, 131 SIMV 10.
  This conflicts with the Figure 7C schematic (low-dose and high-dose plexes); SI Figure S2 sample order agrees with the tables.

Not established: which of Sets 1-6 is monolayer, P-MCTS or Q-MCTS (the main experimental factor). Exhausted: PRIDE record,
paper, all 6 SI files including figures, raw-header paths (only set numbers). The Figure S2 plot groups samples by cell type
but never names a set, so using its order would be inference. The only deposited analysis file is a 67.8 GB .pdResult, not read;
the PD sample labels exported in SI_003 carry only the set number, so it is unlikely to hold the culture model.
No SDRF was built.

To unblock: the authors' set table (Set number -> Monolayer / P-MCTS / Q-MCTS).

Noted: Q Exactive (raw header), NCE 30, Trypsin + Lys-C, PD 2.1 SequestHT/Mascot, 15 ppm / 0.03 Da, Carbamidomethyl C and
TMT6plex fixed, Oxidation M (and protein-level variable modifications, see Methods). Several fractions have re-acquisitions
(timestamped duplicates, one marked CORRUPTED).

# PXD008564 annotation blocked (iTRAQ channel-to-sample map incomplete)

PXD008564 holds CA19-9 immunoprecipitations from mouse and human pancreatic cancer cells and mouse organoid material, in ten iTRAQ experiments with 82 raw files (PMC6705393, PMID 31221853).

**Why it is blocked.** Each iTRAQ channel needs its own SDRF row with a known sample. The deposit identifies some channels only by antibody and number, and others not at all:
- Exp31, Exp32 and Exp33: the Mascot files name the antibody (5B1 or NS19) for four channels each, but not which of the human cell lines (MiaPaCa-2, Capan2, Suit2, hM1-2D) belongs to which experiment or channel.
- Exp3 and Exp4 (mouse): the two ratios are called only "1" and "2".
- 8plex3 and 8plex4: channels are named by a number, a time point and an antibody (for example "17 0H NS19", "25 8H 5B1"). No source explains the numbers 17, 20, 23 and 25.
- 8plex1, 8plex2 and Exp5: the deposited Mascot files are 570-byte error pages without any search data.

The paper does not list the channels. Its supplementary tables (S1, S2, S5, S6) could not be retrieved from the open sources that were tried.

**Already verified, for a future SDRF:**
- **Channel names in the Mascot files:** Exp31 and Exp32: 116/114 = 5B1, 121/118 = NS19. Exp33: 115/113 = 5B1, 119/117 = NS19. 8plex3: 113 to 116 = "17", 0H and 8H, NS19 then 5B1; 117 onward = "20". 8plex4: 113 to 116 = "25"; 117 onward = "23", in the same order.
- **Organism from the searched database:** mouse for 8plex3, 8plex4, Exp3 and Exp4; human for Exp31, Exp32 and Exp33.
- **Instruments from the raw headers:** Orbitrap Fusion Lumos for the 32 8plex and Dannie files, Orbitrap Velos Pro for the Exp files (one Exp header was not read).
- **Modifications:** iTRAQ (K, N-term) and Methylthio (C) fixed; Oxidation (M) and Deamidated (N, Q) variable.

**To unblock:** the channel layout of the ten experiments from the authors or from the supplementary tables, including the cell line or organoid line behind each channel and the meaning of the sample numbers.

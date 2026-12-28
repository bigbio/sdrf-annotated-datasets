# PXD004544 - BLOCKED (replicate type unknown; record label field conflicts)

Label-free SCX-LC-MS/MS (TripleTOF 5600) of DTT-extracted surface proteins from hyphal bodies (in vivo blastospores) of Beauveria bassiana Bb0062 (CGMCC 7.34), grown in Bombyx mori. Twelve wiff files: six SCX-fraction runs in each of two repeats.

Reason: The paper's supplement calls the two run sets "two repeats" (HB_1, HB_2) but no readable source says whether they are biological or technical replicates, so source names and replicate numbers cannot be settled. In addition, `sdrf-tools rules` reports a label blocker because the PRIDE record's structured fields say iTRAQ; the protocol, abstract, acquisition path and peak lists show the runs are label-free.

Unblock: The paper's Methods text or a submitter statement on the two repeats, and a maintainer exception (or a corrected PRIDE record) for the iTRAQ field. A complete draft SDRF is kept; its single source name with technical replicate 1/2 is provisional.

Checked: PRIDE record, file list and README; supplementary Word file (all text, Figures S5 and S6); Europe PMC, Unpaywall and web search for open full text (none); wiff headers; peak lists.

https://www.ebi.ac.uk/pride/archive/projects/PXD004544

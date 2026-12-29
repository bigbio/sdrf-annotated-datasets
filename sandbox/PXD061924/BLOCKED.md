# PXD061924 - BLOCKED (many runs bundled per archive)

HDX-MS study of the RAR/RXR heterodimer (mouse RAR-alpha and human RXR-alpha constructs, expressed in E. coli) with four DNA response elements and NCoR or TIF-2 coregulator fragments; HDX runs on a Bruker solariX XR FT-ICR, peptide mapping on a timsTOF Pro (Tambones et al., Nucleic Acids Res, doi:10.1093/nar/gkaf967).

Reason: The 23 deposited raw archives hold 239 Bruker .d acquisitions; the run folders are not deposited files. Each of the 22 HDX-*.ZIP archives holds 8 to 18 runs (for the state archives: several deuteration times with repeats), so an SDRF row naming the archive cannot state labeling time or replicate, and per-run rows would all name the same file. HDX-RAR-RXR-NCOR-TIF2_ND_FD.ZIP mixes non-deuterated and fully deuterated controls of two different complexes (RR-N, RR-T), and LCMSMS-RAR-RXR-NCOR-TIF.zip holds 8 peptide-mapping runs named for different protein/DNA mixtures.

Unblock: The submitter deposits one archive per .d folder. Alternatively a curator decides that rows may name runs inside a bundle; run names then give state and labeling time.

Checked: PRIDE record and file list, central directory of all 23 ZIP archives (HTTP range requests, member names only), Europe PMC full text of the paper (PMC12489474). The supplementary files were not read: they cannot change how the runs are packaged.

Notes for a later build: the Methods name MmRARA (P11416) and HsRXRA (P19793) constructs but later sentences swap the species prefixes; the PRIDE record lists both human and mouse. Digestion used immobilized nepenthesin-2; the peptide search used no enzyme and no modifications. A purified recombinant sample would take material type synthetic and organism part not applicable.

https://www.ebi.ac.uk/pride/archive/projects/PXD061924

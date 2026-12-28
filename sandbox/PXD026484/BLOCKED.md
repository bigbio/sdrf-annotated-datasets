# PXD026484 - BLOCKED (four TMTpro channels unidentified)

PXD026484 is a human TMTpro 16-plex time course of auxin-induced CTCF degradation in SEM cells (no IAA, 12, 24, 48 h; triplicates), with 4 phosphopeptide runs (P1-P4) and 40 whole-proteome fractions (f01-f40) acquired on a Q Exactive HF (Xu et al., Genome Biology 2021, doi:10.1186/s13059-021-02466-0).

Reason: All runs are TMTpro 16-plex (44 raw files: P1-P4 phosphopeptides, f01-f40 whole proteome). Twelve channels are mapped to groups: 127N,127C,128N = no IAA; 129N,129C,130N = IAA 12 h; 131N,131C,132N = IAA 24 h; 133N,133C,134N = IAA 48 h. Channels 126, 128C, 130C and 132C are assigned to no sample in any source read. They are not empty: their median protein-level signal equals that of the 12 mapped channels (0.99-1.01 of the row mean over 10317 proteins), and their CTCF signal is high (1.50-1.67 of the row mean) at every block position, unlike the IAA-treated channels. The paper, Fig. S13A and Table S6 describe 12 samples only. No source declares the other four channels unused, so they cannot be dropped or written with invented sample values.

Unblock: the submitter states what was labelled with 126, 128C, 130C and 132C (or that they are not study samples). The 12 mapped channels are then ready: 127N/127C/128N no IAA, 129N/129C/130N 12 h, 131N/131C/132N 24 h, 133N/133C/134N 48 h.

What was checked: PRIDE record and file list; full text; supplementary files (Fig. S13, Table S6, review history; text search for channel and TMT terms); JUMP and JUMPq parameter files (channels labelled only S1-S16, comparisons use S2-S4, S6-S8, S10-S12, S14-S16); deposited protein and site quantification tables; raw headers of P1 and f01 (instrument and method name only). No code repository was found in a text search of the paper. The GEO series listed by the paper were not opened.

https://www.ebi.ac.uk/pride/archive/projects/PXD026484

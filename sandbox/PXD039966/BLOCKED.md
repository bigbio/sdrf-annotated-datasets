# PXD039966: blocked, no key for the condition codes

Reason: `no-sample-map`.

The dataset holds chromatin assembled in *Drosophila* embryo extract (DREX) on bead-bound DNA, with and without a 16mer DNA mimic foldamer: 48 sample runs, 9 QC runs, 2 blanks (Q Exactive HF, DDA, label free).

The deposit names the samples `DBK050`/`DBK051`/`DBK052` + `4`/`15` + `1`-`8` and maps every raw file to one such code (`experimentalDesignTemplate.txt`; the headers of the 48 sample runs hold the same code). The first part fits the three independent extracts of the paper and the second part probably means 4 h and 15 min. Nothing explains `1`-`8`.

Looked at: PRIDE record, paper, all supplementary tables and figures, the first author's dissertation (edoc.ub.uni-muenchen.de/34302), all small deposited files, all 59 raw headers, the records of PXD040157 and PXD040158.

The protein intensities show different groups (codes 1, 4, 5 and 6 are alike; code 7 has almost no histones; codes 2, 3 and 8 lack the ORC proteins), but they do not identify a treatment or an amount.

Unblock: a key for the codes 1-8 from the submitters.

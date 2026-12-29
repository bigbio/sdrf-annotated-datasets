# PXD034439: blocked (no-sample-map)

Pistachio root proteome under salt stress (PMID 42978893), 216 Thermo raw files.

The files are named `MA_001` to `MA_072`, each with `Run1` to `Run3`. The count fits the paper's design
(4 treatments x 3 biological replicates x 6 gel pieces x 3 injections), but no source says which number is which
treatment, replicate or gel piece. Checked: PRIDE record, paper, all 17 supplementary files, the header and sequence row
of every raw file, and the deposited mzIdentML and mzML (merged, no raw file names).

The sources also disagree with each other:

| | PRIDE record | paper | raw files |
|---|---|---|---|
| instrument | Q Exactive HF | Q Exactive HF | LTQ Orbitrap Velos (ion-trap CID) |
| labelling | iTRAQ, SCX (data protocol) | label free, 1D gel | - |
| organism | *Arachis hypogaea* | pistachio UCB-1 rootstock | - |

**To unblock:** the submitters' table for MA_001 to MA_072, and a corrected record.

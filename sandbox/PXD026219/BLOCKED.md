# PXD026219: blocked

Reason: validation-error. All 41 raw files are annotated, but `sdrf-tools rules` rejects `characteristics[organism part] = not available` on the QC row (180606_Cesare_QC.raw). A re-search shows a human cultured-cell digest; the cell line, and so the tissue of origin, is not established.

Unblock: a curator, or the submitter, states the cell line or material of the QC run, accepts `not available` for it, or decides to leave the run out.

Second review (FAIL only because of the blocker above). Minor points left open:
- the 10 ppm / 20 ppm tolerances on the QC row are the annotation's re-search windows, not an author search;
- several claims covering all rows rest on paper or mqpar.xml statements that do not cover the QC run, including its "label free" value;
- the collision-energy conflict omits that the PRIDE protocol also states 27/30/32 (raw methods: 28/30/32);
- per-participant height and body mass in the paper's Source Data are not in the SDRF.

# PXD071344: not ready for datasets/

The text below is the annotating agent's report.

# PXD071344: BLOCKED (two T. pseudonana runs carry the same sample name)

No SDRF was built.

Resolved
- Raw-header sample names give run to sample for all 12 deposited runs:
  008574 To_Fe_1, 008576 To_Fe_3, 008577 To_C_1, 008578 To_C_3, 008594 To_Fe_4, 008595 To_C_2, 008596 To_Fe_2, 008597 To_C_4,
  008739 Tp_Fe_1, 008740 Tp_C_2, 008743 Tp_C_3, 008749 Tp_Fe_1.
- T. oceanica (8 runs) is consistent: four runs per condition. The protein table and the authors' Zenodo differential table (10.5281/zenodo.17748824) indicate that "C" is iron-limited and "Fe" iron-replete; this is an inference.

Blocker
- 008739 and 008749 are both named PHAEO_Tp_Fe_1 (acquired about 23 hours apart; no vial position was found in the headers).
- It cannot be told whether 008749 is a reinjection of replicate 1 or a mislabelled further replicate. The T. pseudonana protein table holds eight runs that group four against four, but the article states three biological replicates in the methods and four in the Figure 4 legend.

Other points for a future annotation
- The article's methods name a Q Exactive HF; PRIDE names an Orbitrap Exploris 480. Check the raw header.
- Only four of the eight T. pseudonana runs in the protein table are deposited.

To unblock: the authors' run-to-culture list for 008739 and 008749.

# PXD013008 - BLOCKED (no SDRF built)

Mouse skeletal muscle (tibialis anterior and soleus; not heart, despite the PRIDE organism part) from obscurin / Obsl1 knockouts and controls, TMT 6-plex chemistry with five channels used, 12 fractions per muscle (24 raw files).

Channel map (found): Supplementary Data 1 (MOESM4, sheets TA_proteins and Sol_proteins): TMT6-126 and -127 = wild type, -128 = double knockout, -129 = obscurin knockout, -130 = Obsl1 knockout; same for both muscles.

Reason for blocking: it cannot be established whether channels 126 and 127 are two wild-type animals or one wild-type sample labelled twice.
- No source states the number of animals in the proteome experiment.
- The reporting summary (MOESM3) says biological replicates were used "if not stated otherwise", giving immunoblots and protein level quantifications as examples; it does not mention this experiment's two channels.
- In the authors' own table 126 and 127 agree almost exactly (median absolute log2 ratio 0.03 in both muscles, against 0.17-0.76 for the other channels), which is what a duplicate of one sample would look like.
- The paper's Methods describe an iTRAQ 8-plex TripleTOF 5600 experiment, which is not the deposited TMT Orbitrap data.

Other points for a later run: PRIDE lists LTQ Orbitrap Elite while its protocol says Orbitrap Fusion Lumos (check raw headers); search was PEAKS 8.5 (10 ppm / 0.1 Da, per the mzTab).

What would unblock: the submitter confirming whether TMT 126 and 127 are different mice (and which animals went into each channel).

Status: BLOCKED.

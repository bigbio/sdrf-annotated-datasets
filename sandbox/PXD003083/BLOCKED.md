# PXD003083 blocked

Reason: no-sample-map. No source states which germination time point (0, 12, 24, 36 or 48 h after imbibition) or biological replicate any excised 2-DE spot, and so any deposited MALDI spectrum, came from.
Unblock: the authors state, for every spot number in DEP-MS, DEP-MSMS and the phosphorylated-protein folder, which gel (time point and replicate) it was excised from.

## Detail

- MS_raw.zip (PRIDE) holds ABI 4800 .t2d spectra named by spot number: DEP-MS 88 spots, DEP-MSMS 74 spots (614 spectra), phosphorylated proteins 14 spots (87 spectra). No time point or gel appears in the file names; a text scan of the raw and Mascot files found no gel label.
- Methods: each time point and replicate was run on its own preparative 2-DE gel; spots "were excised from gels". The gel is not named.
- Figure S1 (preparative CBB gels, one per time point) numbers spots on the images. Its legend says only that DEP spots were numbered; it does not say they were excised from that gel. Figure S2 (Pro-Q Diamond) places spots 5, 9, 39, 82, 232, 240 and 301 on a different time point than Figure S1, so a number's position on a figure is not a record of where it was picked. No replicate is given in either figure.
- Table S4 gives %Vol per spot and time point, not the excision source. Table S1 describes the DIGE analytical gels only.
- The LTQ Orbitrap Elite LC-MS/MS runs described for the phosphoproteins are not in the deposit (the phosphorylated-protein folder holds MALDI .t2d). The PRIDE instrument field says Q Exactive, which neither the protocol nor the paper supports.

A submitter who confirms that Figure S1 (and S2 for the phospho spots) marks the excision gel would settle the time points; replicate would stay unknown.

## Public sources

- https://www.ebi.ac.uk/pride/archive/projects/PXD003083
- https://doi.org/10.3389/fpls.2015.01017 (PMC4649031, with supplement)

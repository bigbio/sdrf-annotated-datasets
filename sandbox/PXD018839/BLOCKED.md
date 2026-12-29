# PXD018839: blocked

Reason: no-channel-map (main), contradicting-evidence (plex).
Unblock: the submitters state the TMT kit and the channel of glucose1-3 and Galc1-3.

## Checked
- Paper (PMC7264245): "performed as previously described"; no labelling details.
- Supplementary Data 4 and the deposited Proteomic_WT_gluc_Vs_Galac.xlsx: columns glucose1-3 and Galc1-3, without channels.
- mzIdentML files: SEQUEST scores only, no reporter ions.
- Raw headers: sample ID `sg_pp_ed_tmt6_mito_111516_f1`, method `150min_MS3_TMT6_10notch`, so six channels; PRIDE says TMT10 in one field and 16-plex in another.

The column order of the table is no channel map. Matching channels by protein abundance was not done, because it would only be a reconstruction.

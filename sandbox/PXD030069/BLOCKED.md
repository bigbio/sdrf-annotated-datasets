# PXD030069: blocked after failed review

Reason: failed-review. Open review finding after the one allowed repair pass: source names N2a_control_total_rep1-4 state that the TMT131C samples of total_TE1-4 and the TMT129N-130C samples of supernatant_TT9 are the same lysates. No source states this and the data test does not support it. An open minor finding: the manifest text bases this on equal replicate numbers of Tables S1 and S2, but Table S1 has no control column. The TMT channel map is derived from reporter ion data; no source read states it.
Unblock: Give the TT9 (or TE) control total lysates their own source names and state in limitations that they may be the same lysates, or cite a source that states the identity; correct the manifest text and pass a new independent review. A statement of the channel map from the authors would confirm the derived map.

## What was checked

- Draft SDRF: 132 rows, 13 raw files. It passed the deterministic checks but failed the second independent review.
- The review spot checks supported the channel map, the sharing of heat-shock and inhibitor total lysates, the file mapping and the search settings.
- The TMT channel map was reconstructed from reporter intensities and Supplementary Tables S1/S2. No source read states it; the paper is closed access and was not read.

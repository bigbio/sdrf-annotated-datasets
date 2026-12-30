Reason: no source states which pooled sample, ram or time point the deposited runs hold, so the sample-to-file map (114 mzML runs) cannot be established.

Unresolved per run set:
- SP1/SP2 with 1406/1805 (24 runs, 6 per combination): the paper gives HPA vs LPA pools, 2 biological x 3 technical replicates (the Supplementary Table 5 header shows Trep1-6 per biological replicate). Nothing says whether SP1 is HPA or LPA, or what 1406 and 1805 denote.
- SP1_1..20 and SP2_1..20 (40 runs) and PSB_1..32 (32 runs): gel-band identification runs. The paper names three pools (Lacaune SP, HPA SP, LPA SP; 20-30 bands each); no source says which pool each series is.
- PSB_51, PSB_281, PSB_294 with two date-like tokens each (18 runs): the paper gives 3 rams before and after scrotal insulation x 3 technical replicates. The Mascot search path places them in a "Beliers chauffes" (heated rams) folder, but no source says which date token is before or after, or which of Ram1-3 is 51, 281 or 294.

Unblock: the submitters state, for each mzML file, the pool or ram and the time point (meaning of SP1, SP2, 1406, 1805, PSB, 51, 281, 294 and the date tokens).

Checked:
- PRIDE project record and file list (no sample table or design file deposited).
- Full text of the article as reproduced in the first author's thesis (HAL tel-02800534), sections 2.3-2.13 and results.
- Publisher supplementary tables 1-5 (samples are labelled HPA/LPA, Ram1-3 and time points; no run file names found).
- First bytes of 113 of the 114 Mascot .dat files (search settings and input paths); one header could not be read.
- Header of one mzML file (instrument, software).

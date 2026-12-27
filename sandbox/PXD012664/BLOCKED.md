# PXD012664: not ready for datasets/

Sample identity unresolved.

## Latest review of PXD012664 (FAIL)
Table S1 is transcribed faithfully, but the INF3 proteome channel (127C) is empty-level while unlisted 130C/131 carry sample-level signal; loaded channels are omitted, PERI replicate numbering is broken and the MS1 range contradicts RAW headers.

- **blocker** (comment[label]=TMT127C (PXD012664-ICM3-INF), all INFvsNI_LV_PROTEOME_REDUX and REDUX2 rows): The channel assigned to INF3 holds only empty-channel signal, while 130C and 131, listed as unused, hold full sample-level signal. Table S1 cannot be taken as correct for this multiplex and INF3 cannot be placed from any source. Correction: resolve with the authors, or block the accession; do not assert INF3 on 127C.
- **important** (comment[label] TMT130C and TMT131, INF and PERI sets (proteome and phospho)): These channels carry sample-like signal but have no rows. Correction: identify their content, or annotate them with a source name and reserved words that state it is unknown.
- **important** (comment[technical replicate], PERIvsNI rows): PERI samples are numbered 3,4,5 although they have no replicate 1 or 2. Correction: number PERI samples 1,2 (extra injection 3); only NI samples may continue 3,4,5.
- **important** (comment[ms1 scan range], all rows): SDRF gives 350-1450 from the SI; the two RAW headers read give 350-1400. Correction: use the RAW header value, check one header per run set, and record the conflict.


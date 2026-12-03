# PXD046265 annotation blocked

PXD046265 (MCF7 breast cancer cells, JTB silencing, 2D-PAGE + nLC-MS/MS, Molecules 2023, PMID 38005222, PMC10673289, DOI 10.3390/molecules28227501; the paper cites PXD046265) is a gel-spot proteomics study on a Waters Xevo G2 Q-Tof. Three conditions (control, control_shRNA, sh_JTB; n = 3 biological replicates each) were run on silver-stained 2D gels; 284 dysregulated spots were excised and each analysed by nLC-MS/MS.

The run -> sample key is not available:
- **Deposit:** only run-numbered files `MJ_042322_NNN` and `MJ_042822_NNN` (.raw.zip, .pkl, .dat; roughly 175-180 raw zips, count not exactly re-derived) plus `checksum.txt`. File names carry a date and a serial number only, with no condition, gel, replicate or spot label. No sample sheet was seen in the PX file list.
- **Paper (Methods 3.5 and Results):** states the three conditions, n = 3 each, and 284 selected spots, but gives no table mapping spots or MJ_ run numbers to gel, condition or replicate. A spot is a protein band from a pooled gel comparison (3 vs 3 averages), not a source sample, and the 284 spots exceed the deposited raw count, so a spot -> run key cannot be inferred.
- **Not fabricated:** assigning conditions by run order or by date (0423 vs 0428) would be a guess.

Parameters that are recoverable (PX record: Xevo G2 Q-Tof, PLGS 2.4 -> .pkl, Mascot Daemon 2.5.1, iodoacetamide-derivatised residue and monohydroxylated residue modifications) are not enough without the key.

**Evidence checked:** ProteomeCentral PROXI full record (file list, instrument, publication); Europe PMC record; PMC10673289 HTML (Results and Methods 3.5). PRIDE FTP directory listing timed out; PRIDE API not used.

**To unblock:** the spot/run key (gel, condition, replicate, spot ID per MJ_ run) from the authors or a deposited sample sheet.

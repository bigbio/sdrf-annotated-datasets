# PXD008629 - Jurkat protein half-life (dynamic SILAC)

Reason: no public source assigns the five fraction sets (P72691, P72693, P72695, P72697, P74393) to the harvest time points (3, 8, 16, 24, 48 h) or to replicates.

Unblock: the submitter states time point, biological replicate and SILAC switch direction for each of the five sets.

## Checked
- PRIDE record and file list: 125 raw.gz files (five sets of 25 fractions, B01-B25) and 125 Mascot .dat results; no design or sample file.
- Paper (PMC5871718) Methods and captions: no run or set identifiers. Supplementary tables could not be downloaded (captions describe protein-level results).
- Parameter headers of all 125 .dat files and the header of one raw file per set: no time or replicate information.

## Technical facts for a later annotation
- Organism Homo sapiens; cell line Jurkat (paper: ATCC TIB-152, male).
- Instrument Q Exactive (raw headers); data-dependent top 10; about 2 h gradient; off-line high-pH reversed-phase pre-fractionation.
- Mascot 2.4: Trypsin/P; 10 ppm precursor, 0.02 Da fragment; fixed carbamidomethyl (C); variable protein N-terminal acetyl, oxidation (M), 13C6 on K and R (+6.0201 Da).
- The paper's text gives MS2 resolution 35,000 and +8/+10 Da heavy labels; the raw method read for sets P72695 and P72697 gives 17,500 and the searches use +6 Da. Check these against the data.

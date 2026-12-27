# BLOCKED: MSV000083382


MSV000083382 (TMT10plex HCV infection): 24 fractions of one global TMT10 set of HCV-infected humanized-mouse livers (raw/, Animal_20181121_ER_HStmt_liverHCV_global_fraction1-24), plus two Huh7.5.1dif HCV time-course TMT10 sets (updates/.../HCV_exp1_proteome 25 files, HCV_exp2_proteome 25 files, incl. fxnA). Instrument Q Exactive HF-X (PROXI).

Tried: MassIVE PROXI record (no publication linked, no sample description beyond the summary), related paper Lupberger et al., Gastroenterology 2019 (PMC8318381; methods only say 10-plex TMT 'as described'; Fig. 1B says the 131 channel is an internal reference = mix of all samples for the cell time course, no further channel list; 5 HCV-infected and 5 control mice for the liver set), deposit file list. No channel map, no sample sheet and no day/replicate assignment for exp1 vs exp2 is given; params.xml was not read (may hold credentials; none used).

A channel map would have to be guessed (which of the ten channels are the 5 infected mice, which time point or mock is in which channel), so no SDRF is built.

Unblock: authors' TMT layout (Supplementary Tables of the paper or from the MDC proteomics core), plus the mouse set's raw header method details.

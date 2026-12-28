# PXD001281 - BLOCKED

**Study:** Proteome-wide identification of SUMO2 modification sites (Tammsalu et al., Sci Signal 2014, PMID 24782567, PMC4051997).

Reason: replicates-unknown. The 10 runs cannot be assigned to biological samples or replicates. The paper reports one primary lysate and two parallel reproducibility cultures, and no source read maps any run to a culture, purification or immunoprecipitation. Run names (IP, IPv2, II, I_II; search names vol2, 2_3, together, and 1_4 for a searched run that is not deposited) point to different preparations or pools that are not described. The runs differ in gradient, TopN and fill time, so they are not technical replicates of one another either.

Unblock: the submitter states, for each of the 10 raw files, the culture, nickel purification, digest and immunoprecipitation (or pool) it came from. Table S1/S2 of the paper could not be downloaded and may or may not contain this.

## Established and reusable

- Human HEK293 N3S (Cellosaurus 293 N3S, CVCL_2286) expressing 6His-SUMO2(T90K), heat shock 43 C; Ni affinity, Lys-C (and Glu-C) digestion, anti-K-GG immunoprecipitation; label free, DDA, Q Exactive.
- Per-run gradient, TopN, MS2 settings and digest are in PXD001281.run-settings.tsv.
- Search: MaxQuant 1.3.0.5; Carbamidomethyl (C) was searched as variable according to parameters.txt and the result tables (the paper says fixed); MS2 tolerance 20 ppm (the paper says 0.5 Da); precursor 6 ppm (paper).

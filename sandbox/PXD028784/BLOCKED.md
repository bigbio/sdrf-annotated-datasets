# PXD028784 annotation blocked

PXD028784 (Pandanus amaryllifolius leaf drought stress and recovery, Plants 2022, PMID 35050109, PMC8778612, DOI 10.3390/plants11020221; PX record cites the paper) is a single TMT 10-plex experiment on a Q Exactive. One pooled labelled digest was fractionated at 12.5, 17.5 and 50% ACN, giving 3 deposited RAW files (`Pandanus_DroughtRecovery_12p5.raw`, `_17p5.raw`, `_50.raw`; plus 3 mzML, 2 search-result xlsx, checksum.txt). Conditions: well-watered, drought-stressed (withheld water for 4/7/10/14 d) and recovered (7 d rewatering).

The channel -> sample map is not available:
- **Paper (MDPI full text):** states a 10-plex TMT kit and 1:1 pooling but gives no channel-to-sample table. It also says 5 biological replicates per treatment for protein extraction, which does not map onto 10 channels with 3+ conditions and several drought durations without a key.
- **PX record:** description names the three conditions only.
- **Deposited files:** only the two result xlsx files could hold a map (not opened: binary download was not permitted); no PD study / msf / mqpar files are deposited.
- **Not reached:** Europe PMC supplementaryFiles (not fetched).

Search parameters in the paper (PD 2.1 Sequest HT, 20 ppm, carbonylation of Cys listed as fixed, probably a typo for carbamidomethyl; variable Met-ox, deamidation N/Q, pyro-Glu, N-term acetyl, TMT6plex K/N-term) are inconsistent and unverified against a deposited search file.

**Evidence checked:** PX PROXI record (proteomecentral), Europe PMC record, PMC8778612 text via MDPI.

**To unblock:** the TMT10 channel layout (authors, supplementary table, or the headers of `Pandanus_Drought_Recovery_ResultsOverall_Viridiplantae.xlsx`).

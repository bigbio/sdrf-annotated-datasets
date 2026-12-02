# PXD066081 annotation blocked

PXD066081 (Ceratocystis manginecans infecting Acacia mangium, TMT, Trop Plant Pathol 2025, DOI 10.1007/s40858-025-00768-3, Springer, paywalled) is a single TMT set (plex not stated; PD search lists TMT6plex) on a Q Exactive. The paper does cite PXD066081 in its Data availability statement.

Deposited raw files (re-derived from the PRIDE FTP listing, 2025/12/PXD066081): 4 RAW: `210222_P31721_LabelCheck.raw` (label-check run), and three high-pH fractions `210226_P31721_HpH_12p5.raw`, `_HpH_17p5.raw`, `_HpH_50p.raw`. Also 4 mzML copies and `CeratoTMT.mzid` (500 MB, PD/Sequest result).

The channel -> sample map is not available:
- **PRIDE record (v3 API):** the sample protocol names conditions only in prose (A. mangium seedlings inoculated with isolates CAM and CEP; tissue at 0 h, 1 h, 24 h post-inoculation; labelled with TMT reagents, pooled after label check; Pierce high-pH fractionation). It gives no channel assignment, no replicate count and no plex.
- **Paper:** the abstract speaks of "four groups" (CAM and CEP at 1 h and 24 h) while the PRIDE protocol also lists 0 h; Methods are behind the Springer paywall (only abstract, data availability and references readable), so which groups, replicates and controls occupy which TMT channels is unknown.
- **Deposited files:** no sample sheet or PD study file; only RAW, mzML and a 500 MB mzid (not opened; mzid does not hold a sample/channel table).
- Europe PMC / OA copy: none found (WebSearch returned only the PX record and OmicsDI, whose protocol text is empty).

Search parameters are recoverable from the PRIDE record (PD 2.1 Sequest HT, trypsin, 2 missed cleavages, 20 ppm / 0.02 Da, TMT6plex K/N-term dynamic, carbamidomethyl C static, oxidation M, deamidation N/Q, acetyl N-term dynamic), but with no channel identities no SDRF is emitted. Guessing groups onto channels is not defensible.

**Evidence checked:** PX PROXI record, PRIDE FTP directory, PRIDE v3 project record, Springer article page (preview), OmicsDI page. Scratch: /home/claude/tm1/scratch/PXD066081/px_record_summary.txt.

**To unblock:** the TMT channel layout (plex, channel -> isolate/time point/replicate), e.g. from the authors (Samsuddin Ahmad Syazwan, FRIM) or the paper's Methods/supplement.

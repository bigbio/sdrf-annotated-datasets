# PXD011233 (MassIVE `MSV000082987`): Proteomic profiling of HIV infection of human CD4 T cells

Reason: No trustworthy SDRF can be built. (1) The only deposited vendor files, Load_it45.wiff and Load_it46.wiff, have companion .wiff.scan files of 15,468 and 8,752 bytes, too small to hold the LC-MS/MS spectra, and nothing links them to a donor, cell population or replicate (created July 2016, method Load_it_long, batches Sample027/Sample029). The quantitative data are deposited as 96 MGF peak lists; the one inspected (repli4_vsvg_MGFPeaklist_2.mgf) cites 0807tans_021.wiff and 0807tans_090.wiff, which are not deposited, and peak lists may not be used in comment[data file]. (2) The run is isobaric-multiplexed and the reporter channel for each of V-, G- and G+ is not stated in any source that could be read: the article Methods are paywalled, the supplement does not give it, and the four deposited search exports are identical one-row stubs.

Unblock: 
- The .wiff plus complete .wiff.scan files that produced the peak lists (the 0807tans_*.wiff series and its equivalents for all four replicates).
- The reporter channel assigned to V-, G- and G+ in each iTRAQ experiment (the article Methods may state this).
- A file list mapping each acquisition to donor, replicate run and fraction.
- The role of Load_it45.wiff and Load_it46.wiff.

## Checked

- `https://massive.ucsd.edu/ProteoSAFe/QueryMSV?id=MSV000082987`
- `https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD011233`
- `https://doi.org/10.1038/s41564-019-0372-2`
- `https://web.archive.org/web/20221222015512/https://www.nature.com/articles/s41564-019-0372-2`
- `https://web.archive.org/web/20250706115101/https://static-content.springer.com/esm/art%3A10.1038%2Fs41564-019-0372-2/MediaObjects/41564_2019_372_MOESM1_ESM.pdf`
- `https://web.archive.org/web/20250706115059/https://static-content.springer.com/esm/art%3A10.1038%2Fs41564-019-0372-2/MediaObjects/41564_2019_372_MOESM2_ESM.pdf`
- `https://web.archive.org/web/20220404143659/https://static-content.springer.com/esm/art%3A10.1038%2Fs41564-019-0372-2/MediaObjects/41564_2019_372_MOESM3_ESM.xlsx`
- `https://web.archive.org/web/20220404143655/https://static-content.springer.com/esm/art%3A10.1038%2Fs41564-019-0372-2/MediaObjects/41564_2019_372_MOESM4_ESM.xlsx`
- `https://web.archive.org/web/20220404143659/https://static-content.springer.com/esm/art%3A10.1038%2Fs41564-019-0372-2/MediaObjects/41564_2019_372_MOESM5_ESM.xlsx`
- `https://web.archive.org/web/20220404143701/https://static-content.springer.com/esm/art%3A10.1038%2Fs41564-019-0372-2/MediaObjects/41564_2019_372_MOESM6_ESM.xlsx`
- `https://communities.springernature.com/posts/a-battle-between-human-and-hiv-revealed-by-proteomics`

## Notes for a later annotation

- Primary human CD4+ T cells from two donors, activated and infected with VSV-G-HIV-GFP for two days (Supplementary Data Set 1 legend).
- Three populations: mock-infected (V-), GFP-negative (G-) and GFP-positive (G+), separated by FACS; each profiled in duplicate runs per donor (Supplementary Data Set 1 legend).
- Healthy participants were aged 16-40 (reporting summary); this is a cohort range, not per-donor age.
- Deposit declares iTRAQ4plex (UNIMOD:214). In the one inspected peak list, reporter ions 114, 115 and 116 dominate; this suggests a three-channel layout but is an observation, not a channel map.
- Peak-list folders Replicate_1 to Replicate_4 may correspond to Donor 1/2 x Replicate 1/2; this is not verified.
- Repository instrument is TripleTOF 5600; the Load_it45.wiff header contains the component ID TripleTOF 5600+. It is not established that the peak-list runs used the same instrument.

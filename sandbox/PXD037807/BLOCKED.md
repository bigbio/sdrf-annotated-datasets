# PXD037807 - BLOCKED

## Reason
The deposited raw files are four TMT10 runs (batch A of the study), and no public source says which animal and time point is in which run and channel. No channel map, no SDRF.

A second blocker applies to the other half of the study: batch B (DIA, days 6 and 28) is deposited only as a Spectronaut `.sne` file (`20200729_093930_HT940_CompleteData.sne`), with no raw files.

## What is known
- Batch A (TMT): pre-irradiation samples from all animals (n = 10) and irradiated animals on days 1, 3 and 7 (n = 8), per the paper's Methods. TMT ratios were computed against a common reference.
- Four raw files, `tk170831_YL572_TMT_test_set1..4.raw`. The headers read for sets 1, 3 and 4 give Orbitrap Fusion and a `tmt10_MS3` method. PRIDE lists LTQ Orbitrap, which disagrees with the headers. Set 2's header could not be read (connection reset).
- Supplementary table 1 lists eight irradiated animals (2001-2004 male, 2501-2504 female) with their sampling days. It has no plex or channel assignment, and does not list the two unirradiated animals.

## What was checked
- PRIDE record and complete file list: https://www.ebi.ac.uk/pride/archive/projects/PXD037807
- Full text (Europe PMC, PMC10031949): https://doi.org/10.1186/s12864-023-09230-7
- All nine additional files, retrieved from the publisher's figshare deposit (spreadsheets searched for TMT, channel and set terms; the slide figure read).
- The first 2 MB of raw files 1, 3 and 4: acquisition method and file path only, no sample names found.
- Unavailable: Springer supplement links and the article page (HTTP 503), Europe PMC supplementaryFiles (HTTP 500), `sdrf-tools channel-evidence` (Europe PMC 503). The same additional files came from figshare.
- Not read: the 7.6 GB `.sne` file (it belongs to the DIA batch, not to the TMT runs), and the earlier work the paper cites for the TMT method.

## What would unblock it
The submitters' TMT layout: for each of the four sets, the animal code and time point (or common reference / empty) in each of the ten channels, including the identity of the two unirradiated animals. For the DIA batch, deposit of the raw files and a run-to-sample list.

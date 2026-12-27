# PXD047527: sandbox draft, no TMT channel map

Status: BLOCKED. Total cell pellets of 143B cells: DPI (diphenyleneiodonium), riboflavin-free medium and control. TMT 10-plex, 5 raw files. The draft has one row per raw file and channel (50 rows). It has no sample assignment.

## What is unknown and why
- Channel map: the supplement of the paper (doi:10.1016/j.redox.2023.103001, mmc3.xlsx) names nine samples (DPI1-3, NoRB1-3, WT1-3). No source connects them to channels, and no source says what the tenth channel holds. Treatment and culture medium are `not available`, and the replicate columns are left out.
- The cell line values are the same in all ten channels, because the text names only 143B cells. This is not confirmed for the tenth channel, which can be empty or a pool.
- Role of the five raw files: no source states it. The headers show that they are not one simple series. So the fraction identifier is `not available`.

| Raw file | Instrument in the header | Original name in the header | Vial |
|---|---|---|---|
| A_TMT1.raw | Orbitrap Fusion | A_TMT1 | C3 |
| A_TMT2.raw | Q Exactive HF | Andrea_TMT3 | F3 |
| A_TMT3.raw | Q Exactive HF | Andrea_TMT3_20220515100600 | F3 |
| A_TMT4.raw | Q Exactive HF | Andrea_TMT3_20220515145003 | F3 |
| A_TMT5.raw | Q Exactive HF | Andrea_TMT3_20220515193358 | F3 |

- Because of this, it is also not confirmed that all five files hold the same TMT set.
- Modifications: no source states them. The deposited .msf files only export spectra and hold no search. The column is `not available`.

## Conflicts in the sources
- Instrument: the PRIDE record says Orbitrap Fusion, and the paper says Q Exactive HF. The draft uses the raw file headers, which show both.
- The paper says top 20. The method of the Q Exactive HF files has TopN 15.

## What would unblock it
From the authors: the TMT channel map, the role of the five raw files, and the modifications of the search.

## Check
`parse_sdrf validate-sdrf` reports one error: `not available` in the fraction identifier. No independent review was done.

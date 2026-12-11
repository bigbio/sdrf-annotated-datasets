# PXD024353 annotation report

**Status: BLOCKED.** No SDRF was built. See `annotations/PXD024353.BLOCKED.md` for every source checked.

## Why

The study is TMT 6-plex: 4 tag sets (`2018-10-08_AE_1..4`), each fractioned into 13 high-pH fractions, giving 52 Thermo RAW files. Twelve samples (HepG2 monolayer D0 and spheroids D14, D21 and D28, three biological replicates each) and a pooled reference were labelled. The paper says the replicates "were divided across tag sets and randomized across the 6-plex tag sets". No source gives the channel → sample assignment for any set. Thirteen samples spread over 24 channels also means some samples repeat across sets in an unknown way. Building an SDRF would mean inventing channel identities, so the accession is blocked (sdrf-annotate Step 6.1).

## What would unblock it

A per-set table mapping TMT126-TMT131 in each of the four tag sets to its sample (group D0/D14/D21/D28/Pool and replicate), for example the Scaffold `.sf3` isobaric-sample setup or an author-supplied design sheet.

Evidence copies: `annotations/evidence/PXD024353/`. Not committed.

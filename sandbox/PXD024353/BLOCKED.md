# PXD024353 — annotation blocked

## Blocking issue

The study is TMT 6-plex: 4 tag sets (`2018-10-08_AE_1..4`), each fractioned into 13 high-pH fractions, giving 52 Thermo RAW files. Twelve samples (HepG2 monolayer D0 and spheroids D14, D21 and D28, three biological replicates each) and a pooled reference were labelled. The paper says the replicates "were divided across tag sets and randomized across the 6-plex tag sets". No source gives the channel → sample assignment for any set. Thirteen samples spread over 24 channels also means some samples repeat across sets in an unknown way. Building an SDRF would mean inventing channel identities, so the accession is blocked (sdrf-annotate Step 6.1).

## Channel-map ladder worked

1. **Paper and supplementary** (Ellero et al., Sci Rep 2021;11:10861, PMC8149451). The Methods describe the design and the randomisation but give no table. Supplementary Information 1 (PDF, `41598_2021_89907_MOESM6_ESM.pdf`) has no TMT channel table. Supplementary Information 2 (`MOESM7_ESM.xlsx`, Supplementary Tables 1-12) has only per-group quant columns `D0C1..D28C3`, with no tag or set.
2. **Deposited PRIDE files.** These are 52 RAW files, 4 Scaffold mzIdentML exports (`2018_10_AE_Rep{1..4}_First*.mzid.gz`) with their MGFs, and one mzML. The mzid `AnalysisSampleCollection` names each set only as `scaffold:/Isobaric+Tag+Samples/Rep-1` (etc.), with no per-channel sample names. There is no sample sheet, `.msf` or Scaffold `.sf3`.
3. **Europe PMC supplementaryFiles** for PMC8149451. These are the same files as rung 1, plus 5 microscopy videos.
4. **Data Availability / external repositories.** The paper cites only PXD024353, with no Zenodo, figshare, GitHub or OSF deposit.
5. **Cross-validation.** Not possible without a candidate map.

Evidence copies: `annotations/evidence/PXD024353/` (pride.json, files.json, manuscript.txt).

## Evidence needed

A per-set table mapping TMT126-TMT131 in each of the four tag sets to its sample (group D0/D14/D21/D28/Pool and replicate), for example the Scaffold `.sf3` isobaric-sample setup or an author-supplied design sheet.

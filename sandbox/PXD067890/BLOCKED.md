# PXD067890 - BLOCKED

**Project:** TMT-based quantitative proteomic analysis of serum from patients with postherpetic neuralgia reveals a key role of Endoglin in neuropathic pain via TGF-β/Smad2 signaling
**Publication:** doi:10.3389/fnmol.2025.1603619 (PMID 41030313)
**Reason:** no source states which TMT channel holds which participant or group.

## What was checked

- 15 fraction files of one TMT 6-plex and the article
- The deposited Proteome Discoverer study: it flags channel 126 `SampleType=Control` and channels 127-131 `SampleType=Sample`, with no patient or healthy label
- The paper and PRIDE describe TripleTOF and iTRAQ 8-plex; the deposited runs are Q Exactive with TMT

## State of the draft

The SDRF, evidence manifest and provenance record in this folder pass validation but do not give the study design: channels 127-131 have disease `not available`. Channel 126 is `normal` on the strength of the `SampleType=Control` flag alone, which need not mean a healthy participant; confirm it before promoting the file.

An earlier draft that relied on an inferred channel map failed review and was withdrawn.

## What would unblock it

The submitter's sample sheet (channel to participant and group) and an explanation of the platform discrepancy.

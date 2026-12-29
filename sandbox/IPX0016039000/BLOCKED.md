# IPX0016039000 (PXD075800) — BLOCKED

- iProX: IPX0016039000 — https://www.iprox.cn/page/project.html?id=IPX0016039000
- ProteomeXchange: PXD075800 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD075800
- Publication: PMID 42619132 / doi:10.1021/jacs.6c13532 (JACS) — not open access, no PMCID

## Status

**BLOCKED — no SDRF generated.** The runs are multiplexed 2- and 3-channel acquisitions whose
channel-to-sample map is not in the record.

## Dataset

CAT-Golgi photocatalytic Golgi proteomics. Subproject IPX0016039001 holds 30 raw runs:
`HEKa_1..3`, `Hela_1..3`, `K562_1..3`, `dynamic_K562_1..3` and `jurkat_fraction_{1,2,3}_{1..6}`.

## Why it is blocked

1. **The runs are multiplexed, not single samples.** The deposited MaxQuant peptide tables name the
   channels: `HEKa_1_peptides.txt` and `jurkat_1_peptides.txt` carry `Intensity L` and `Intensity H`,
   and `dynamic_K562_1_peptides.txt` carries `Intensity L`, `Intensity M` and `Intensity H`. Each run
   therefore holds two or three labelled samples, and an SDRF row must map one channel to one sample.
2. **No channel map.** Neither the deposit nor the record states which sample is light, medium or
   heavy in each run, nor which reagent produced the channels. For the dynamic K562 runs a three-point
   series is implied, but the time points and the treatment (the abstract mentions Brefeldin A-induced
   Golgiphagy) are only asserted at the abstract level, not per channel.
3. **The paper is closed access.** PMID 42619132 is not OA and has no PMCID, so the Methods that would
   carry the channel map are unavailable; PROXI still records the dataset as publication pending.

Assigning channel identities would fabricate the design.

## Sources exhausted

- iProX subproject record and full file list (30 raw + 30 MaxQuant outputs)
- Deposited peptide tables (range-fetched headers showing Intensity L/H and L/M/H)
- PROXI record and paper metadata; JACS page not accessible
- Europe PMC (one record, not OA, no PMCID)

## What would unblock it

The paper's Methods (channel/reagent table) or a sample sheet mapping, for each run, light/medium/heavy
to cell line, condition and replicate.

# PXD072137: BLOCKED

## Reason

No public source says which of the 20 runs (`Amostra1.d` to `Amostra20.d`) belongs to which
group (negative control, NC, or Salmonella Pullorum, PC) or time point (24 h or 48 h after
inoculation). The study's factor values therefore cannot be assigned to any run.

The number of embryos per run is also not stated. Supporting Table S1 gives a proteomics
subset of 10 embryos for each of the four group/time combinations (40 embryos), but 20 runs
are deposited. Pooling in pairs, or any other arrangement, would be an assumption, so source
names and biological replicates cannot be established either.

No SDRF was built. Splitting the numbered runs into blocks of five would be a guess.

## Evidence checked

- PRIDE project record and file list (20 `.d.zip`, 20 `.mzML`, 20 `.mzXML`): no design,
  sample sheet or search-result file.
- Publication: J Proteome Res 2026, 25(10):5159-5172, doi 10.1021/acs.jproteome.6c00153,
  PMC13640419 (open-access full text). Run names are not mentioned and no code or data
  repository is linked other than PXD072137.
- Supporting Information `pr6c00153_si_001.pdf` (ACS figshare, article 33405732): Table S1 only,
  with embryo counts per group and time point and no run names.
- Metadata inside all 20 `.d.zip` archives, `AcqData/sample_info.xml`: sample names are
  `Amostra1` to `Amostra20`; sample group, sample information, comment and level name are empty.
- `AcqData/Worklist.xml` of `Amostra20.d`: lists all 20 runs; sample group, sample information and
  description fields are empty.
- The `.mzML` and `.mzXML` headers were not read.

## What would unblock it

A table from the authors with, for each `Amostra1` to `Amostra20`:

1. group (NC or PC) and time point (24 h or 48 h);
2. the embryo or embryos in that sample (pool membership if pooled);
3. whether any two runs are repeat preparations or injections of the same sample.

## Notes for a later annotation

- Organism Gallus gallus (Hy-Line); serum from the umbilical vein at 10.5 or 11.5 days of
  embryonic development; inoculation at 9.5 days (publication, Experimental Procedures).
- Instrument: the raw files record `QTOF-6520B` (model G6520B in `Devices.xml` of
  `Amostra1.d`). The PRIDE record lists the 6520A, so use the 6520B.
- All 20 runs name the same acquisition method (`novoPeptide_ms_ms.m`). They were acquired
  from 2025-02-14 to 2025-02-18, in numerical order.
- Abundant proteins were depleted with a Human 14 column; trypsin; dithiothreitol and
  iodoacetamide (PRIDE sample processing protocol).
- Search: Spectrum Mill, UniProt Gallus gallus, mass accuracy threshold below 10 ppm
  (publication). No search parameter file is deposited.

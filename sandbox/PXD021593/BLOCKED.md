# PXD021593: BLOCKED (run-to-sample mapping cannot be established)

## Reason
The 180 runs are in-gel digests of individual 2D gel spots. No source read says which gel, culture condition
(adherent or non-adherent) or biological replicate any run comes from. That comparison is the design of the study.

- The paper describes 2D gels on biological quadruplicates (S1 Table columns Adh1-Adh4 and NAD1-NAD4), with
  quantification on the gel images. Its supplement tables (S1, S2, S4) name no run or raw file, and S1-S3 Fig
  captions describe gel images only.
- The paper reports 111 identified spots of 198 selected. The deposit holds 180 runs, with no spot list linking them.
- The deposit does not look like a single experiment:
  - Waters raw headers (70 runs) were acquired from June 2013 to October 2017, with sample descriptions that are
    laboratory job codes (2009/55/39 to 2009/55/109) or bare spot numbers ("SPOT 57" and others).
  - Mascot search files carry dates from 2010 to 2020 and job codes up to 2009/55/118-119. Some were searched
    against databases named Macrophage_DCpSP_AO, Vertebrate_DCpSP_FD or a decoy database.
  - It is therefore not established that every run comes from the adherent versus non-adherent gels, or even from
    RAW 264.7 cells. That some runs are reference identifications from earlier gel series is an inference.
- The paper names only a TripleTOF 5600. The deposit also holds Waters raw and Bruker .d files.

An SDRF would need an invented condition, replicate and, for part of the runs, cell source. None was written.

## Sources read
PRIDE record and file list; full text (PMC8162644); S1, S2 and S4 Tables and the response-to-reviewers file from
the PLOS site (Europe PMC supplementaryFiles returned HTTP 429); the header of all 180 Mascot .dat files;
_HEADER.TXT of the 70 Waters raw archives. S3 Table, the cover file and the gel images were not opened.
Wiff and Bruker files were not opened.

## What would unblock it
A table from the submitters giving, for each of the 180 data files: spot identifier, the gel it was excised from
(condition and replicate, or an explicit pool), the cell type, and whether the run belongs to this study at all.

## Partial file
run_inventory.tsv: data file, matching search file, search date, database, search title, and (Waters only) raw
header acquisition date and sample description (a surname prefix in some titles is removed). It is not a sample mapping.

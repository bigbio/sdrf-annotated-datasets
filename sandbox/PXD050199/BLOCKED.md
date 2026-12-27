# PXD050199: BLOCKED (no acquisition data files deposited)

## Reason
PRIDE holds no vendor raw files (and no mzML/mzXML) for this dataset. The 88 files listed by the
PRIDE API are 28 `.dta` and 28 `.MGF` peak lists, 28 `.mzid.gz` results, and 4 files in category RAW
that are not acquisition data: 2 Scaffold `.sf3` files and 2 Scaffold protein report `.xml` files
(the archive directory also has `checksum.txt`). `comment[data file]` must name the run's data file,
and the annotation rules exclude MGF/DTA peak lists. No SDRF was built.

## What would unblock it
- The submitters deposit the 28 Thermo `.raw` files in PRIDE (the paper says raw data are available
  from the lead investigator on request), or
- a maintainer decides that the deposited `.MGF` peak lists may be referenced for this dataset.

## What is already established (for a later run)
Sources: PRIDE record; Europe PMC PMC10543281 (Research Square preprint, PMID 37790429); two mzIdentML
files (one human, one mouse run); the two Scaffold XML reports.

- `run_map.tsv`: 28 runs (10 human, 18 mouse) with the Scaffold sample name of each.
- Human: 10 patient catheters (Pt1, 2, 10-14, 27-29), 24-26 h dwell time, one run each.
- Mouse: female C57BL/6 (about 6 weeks), 6-mm silicone catheter, mock (C) or E. faecalis OG1RF
  infected (CI), 1/3/6/9/12 h and 1/3/7/14 days. Paper: five catheters pooled per sample.
- Instrument: LTQ Orbitrap Velos (PRIDE CV); protocol text says Velos Pro. 1 h gradient, trypsin.
- Mascot 2.5.1, 10 ppm precursor, 0.3 Da fragment, 3 missed cleavages; Oxidation (M) and protein
  N-terminal Acetyl variable; Carbamidomethyl (C) variable in the human run checked, fixed in the
  mouse run checked (check all 28 mzid files).

## Open points to settle if unblocked
- 6 h runs: file `05_32gel_6hC` carries Scaffold sample name "06. 6hCI" and `06_32gel_6hCl` carries
  "05. 6hC". The infection status of these two runs is contradictory in the deposit.
- File `08_32gel_9hC_2` carries sample name "08. 9hCI": the file name suggests a second mock sample,
  the Scaffold name an infected one.
- Files named `24hC_2` / `24hCl_1` carry sample names "1dC" / "1dCI".
- The protocol says NCBInr; the mzIdentML files checked name UniProt FASTA databases.
- The PRIDE sample processing text omits fractionation; "gel" in the run names does not by itself
  establish whether each run is a whole lane.

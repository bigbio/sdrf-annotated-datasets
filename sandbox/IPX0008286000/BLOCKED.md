# PXD050254 / IPX0008286000 - BLOCKED

**Project:** Proteomics of *Escherichia coli* W3110 and W3110 ΔaceE.
**Subproject IPX0008286001:** *E. coli*, Q Exactive HF-X, TMT.

## What the deposit contains
- Ten RAW runs `HFX6_FFRA21H000642-1A` ... `000651-1A`.
- A generic `0.1.raw_file_README.txt` that only explains what RAW files are; it maps no runs.
- Protocol: protein extraction, TMT labelling, fraction separation, LC-MS/MS; search against `Escherichia_coli_uniprot_2020_7_2.fasta`.

## Why no SDRF is proposed
The experiment is TMT-based, but the deposit gives no TMT channel map and no run-to-strain map: it does not state which channels hold W3110 and which hold W3110 ΔaceE, how many replicates, or whether the ten runs are ten fractions of a single TMT plex or several runs/plexes. The run names are sequential instrument IDs with no genotype information.

An SDRF needs one row per (sample, TMT channel, run) with `comment[label]`. With ten unlabelled runs and no channel table, any channel assignment or run grouping would be fabricated.

## What would unblock it
The TMT design: plex size/kit, channel -> (W3110 / ΔaceE, biological replicate) map, and whether the ten RAW files are fractions of one plex or separate runs.

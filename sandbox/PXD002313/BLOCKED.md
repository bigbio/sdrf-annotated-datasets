# PXD002313 annotation blocked

PXD002313 (Plasmodium GAPDH PTMs; seven Agilent `.d.zip` archives) has archive-level metadata but no run-to-sample key.

- All seven archives match the accession-bound PRIDE file list.
- Embedded `sample_info.xml` / `Worklist.xml` give vendor sample names, acquisition times, paths, and some 1D/2D gel clues.
- None of those records, nor the publication, identify each run’s GAPDH band, subcellular fraction, or biological sample.

**Evidence checked:** PRIDE project/files JSON; ZIP central directories and small XML members via HTTP byte ranges; publication; campaign note at https://github.com/thanadol-git/NordicSDRF/blob/codex/india-lowest-20/results/india/sandbox/PXD002313/README.md

**To unblock:** a mapping of each `.d.zip` archive to GAPDH band / fraction / biological sample from a sample sheet or the authors.

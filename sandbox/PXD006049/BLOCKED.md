# PXD006049: not ready for datasets/

The sample identity is not resolved. The authors do not say which run belongs to which nanoparticle formulation, and one sample fits none of the published formulations.

## What the deposit contains

- 12 raw files (LTQ Orbitrap Velos, DDA, label-free) and 12 `.msf` search files. There are six samples with two runs each.
- Paper: Nat Nanotechnol 2017, [10.1038/nnano.2017.113](https://doi.org/10.1038/nnano.2017.113), PMC5587366. Proteins from the supernatant of irradiated B16-F10 cells were captured by antigen-capturing nanoparticles.
- Supplementary Table 1 of the paper gives PSM counts of 22 proteins for five formulations: PLGA, DOTAP, NH2, Mal and mPEG.

## The conflict

- **Number of samples.** The deposit has six samples. The table has five formulations.
- **Sample names.** The file names have only a date and a sample number (S1 to S4). The PRIDE record, the raw file headers and the paper do not link these numbers to a formulation.
- **The sample 2014 S2** (`2014_08_13C_P307_Wang_S2.raw`, `2014_08_14E_P307_Wang_S2.raw`) fits none of the five formulations. It has about 6,800 PSMs, the most of all samples. Fig. 2a has a sixth group, "Detected Proteins". This sample could be that group, but the paper does not say how the group was prepared.

## What the data suggest (not in the SDRF)

We counted the PSMs of the 22 proteins in the deposited `.msf` files (rank 1, q-value up to 0.05, average of the two runs). We compared the counts with Supplementary Table 1. This is our own comparison and no statement of the authors.

| Sample | Best fit | Mean difference in PSMs | Correlation | Next smallest mean difference |
|---|---|---|---|---|
| 2014 S2 | none (closest: PLGA) | 21.86 | 0.017 | 24.05 (Mal) |
| 2014 S3 | PLGA | 0.68 | 0.999 | 11.05 (DOTAP) |
| 2014 S4 | DOTAP | 0.32 | 0.998 | 3.77 (Mal) |
| 2015 S2 | Mal | 0.23 | 0.981 | 1.55 (mPEG) |
| 2015 S3 | NH2 | 0.41 | 0.979 | 1.36 (mPEG) |
| 2016 S1 | mPEG | 0.00 | 1.000 | 1.27 (NH2) |

- The counts are close to the published values, but not always the same. For example, Dag1 in 2014 S3 has 2.5 PSMs, and the table has 4 for PLGA.
- The mPEG match is weaker than its numbers suggest. Only one of the 22 proteins (Hist1h2ah) has PSMs in 2016 S1. The match agrees with the statement of the paper that the mPEG nanoparticles captured very little protein.

## What the draft SDRF contains

- One row per run. `sample preparation` is `not available` for all six samples, and there is no factor value. `sample name` has the year and the sample number of the file name.
- For 2014 S2, `treatment`, `dose` and `sample matrix` are also `not available`, because no source describes this sample. Its cell line is taken from the other samples of the project.
- There is no biological replicate column, because no source describes biological replicates. The two runs of a sample are technical replicates.
- Instrument, scan range, collision energy and search settings come from the raw files and the `.msf` files.
- `parse_sdrf validate-sdrf` gives no error on the draft. This does not make the draft complete.

## What would unblock it

A list from the authors with the formulation of each of the six samples, and the content of 2014 S2.

## Files

- `sandbox/PXD006049/BLOCKED.md`: this note
- `sandbox/PXD006049/PXD006049.sdrf.tsv`: draft, not complete

# PXD057656: BLOCKED

## Reason

No source states which condition or genotype each of the 8 deposited runs (240515_P4803_L1 to L8) belongs to.

- The paper's lung proteomics has 24 samples: WT, C8/R3-/- and R3-/- mice, each mock or SARS-CoV-2 P21 infected, n = 4 per group (Fig. 2 and Fig. S2 legends). The deposit holds 8 runs (submission type PARTIAL).
- The deposited Spectronaut setup lists every run as "Condition: Not Defined", with replicate numbers 1 to 8 in run order. The experiment is named "P4803_lungs_UT_3dpi"; "UT" is not defined anywhere that was checked.
- The raw file headers of all 8 runs give the file path, the vial position (B:B2 to B:B9) and the instrument method, and no sample name, comment or group.

## What the deposited protein table suggests (inference, not a sample map)

- L5 to L8 show a clear interferon response compared with L1 to L4 (for example Ifit1, about 250-370 in L1-L4 and 5,600-11,200 in L5-L8; Saa3 quantified only in L5-L8). This is compatible with L1-L4 mock and L5-L8 infected.
- Casp8 and Ripk3 protein groups are quantified in all 8 runs. This is compatible with all 8 being wild type, and hard to reconcile with C8/R3-/- or R3-/- samples.

Neither observation is a statement by the authors, so no infection status, genotype or biological replicate was assigned from it.

## What would unblock

A run-to-sample table from the submitter or authors, giving for each of L1 to L8 the genotype (and strain background), mock or infected, and the individual mouse. It would also help to know whether the other 16 samples of the published experiment are deposited elsewhere, and whether these 8 runs belong to it at all.

## Evidence checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD057656
- Article full text: https://doi.org/10.1038/s41467-025-65098-z (PMC12615602)
- Supplementary files from Europe PMC: supplementary information PDF, peer review file and source data workbook (MOESM1, MOESM3, MOESM4 text or sheets). The source data workbook has no proteomics sheet. A text search of MOESM2 for "proteom" and the run labels found nothing.
- Lung_3dpi_output.rar from PRIDE: Spectronaut setup, protein quantity report, log and params.
- The RAR headers of the 8 raw archives (one .raw each) and the first 3 MB of each archive, for the raw file headers.
- The file listing of Lungs_UT_3dpi_spectronaut.rar (a single .sne file). The .sne file itself was not downloaded or read.
- A PRIDE keyword search (Tanzer, caspase-8), which showed no other deposit of this study by title, and a Europe PMC preprint search, which showed no preprint of this article by title.

## Technical values already established (for a later annotation)

- Mus musculus, lung, 3 days post infection.
- Orbitrap Astral, Vanquish Neo, DIA; method "20min_2Dw_300w_380-980" (25 min run time). Protocol: precursor scan 380-980 m/z, 300 windows, HCD 25% collision energy.
- Trypsin and Lys-C digest; search enzyme Trypsin/P, up to 2 missed cleavages.
- Carbamidomethyl (C) fixed; Acetyl (protein N-term) and Oxidation (M) variable.
- Spectronaut 19.0, directDIA; MS1 and MS2 tolerances set to Dynamic in the Pulsar search (no fixed ppm value).
- Each deposited raw file is wrapped in its own .rar archive (240515_P4803_L1.rar holds 240515_P4803_L1.raw, and so on).

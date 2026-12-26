# PXD008635: not ready for datasets/

The text below is the annotating agent's report.

# PXD008635: BLOCKED (sample-to-file mapping cannot be established)

Study: mPDP of 17-AAG in resting primary human T cells (Savitski et al., Cell 2018, PMC5871718). Reductive-dimethyl duplex: each run mixes a light (CH2O) reference with a heavy (13CD2O) pulsed sample.
125 raw files fall into 8 plate series (P0135520, 523, 526, 529, 532, 535, 538, 541). Two donors x vehicle/17-AAG x 24/48 h gives 8 mixtures, but nothing says which series is which donor, treatment or time point.

Checked: PRIDE record, full paper, supplements mmc1-mmc6 (PMC open-data bucket), Mascot .dat headers (search parameters and file path only), raw-file headers of one file per series (autosampler position and method only). Europe PMC supplementaryFiles returned a server error; the PMC bucket served the same files.

Needed to unblock: the authors' list of plate series to donor/treatment/time.

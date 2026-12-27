# PXD025725: not ready for datasets/

The text below is the annotating agent's report.

# PXD025725 - BLOCKED (no SDRF built)

90 raw files of purified FBN1/FBN2/LTBP1 (recombinant from HEK293T conditioned medium; endogenous FBN1 from dermal fibroblasts).

What is established
- Construct, digest and cell genotype per run: file names plus Mass_spec_Data_Figute_Match.xlsx (deposit) and supplement Tables S5-S39.
- Table S40 (mmc38.xlsx): 3 transfections per cell condition (recombinant) and 3 immunoprecipitations (endogenous).

What is not established
- Many protein/genotype conditions have runs from more than one digest (trypsin, trypsin+V8, V8, chymotrypsin), e.g. LTBP1 has 3 trypsin
  and 3 trypsin+V8 runs per genotype, and FBN1-N/FBN2-N have single trypsin+V8, chymotrypsin or V8 runs beside 3 trypsin runs.
  No source says which transfection each extra digest came from. Giving each digest its own source name would assert distinct
  biological samples; pairing them by run number or date would be an inference.
- Also: the FBN1-C and FBN2-C runs have no replicate count in Table S40, and the figure-match sheet lists WT FBN2-N sample IDs under the
  double knockout (a copy error relative to the file names).

What would unblock it: the authors' mapping of each run to a transfection/purification.

Sources: PRIDE record and file list, article full text, supplements mmc1-mmc38 (PMC open-access bucket), figure-match sheet.

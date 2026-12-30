# PXD036544: Proteomic analysis of Adnp mutant mice

Reason: Cannot satisfy both omission safety and the corpus curation organism-part gate without fabricating metadata: PXD036544 (MSV000090257) is a 10-plex TMT dataset with no author-published channel-to-sample map. While MS2 reporter-ion re-extraction against Supplementary Table 8 reconstructs the 8 study channels (WT_1..WT_4 = TMT126..TMT128N; HT_1..HT_4 = TMT128C..TMT130N) and shows that mean(TMT130C, TMT131) is the active reference denominator (r=0.9997; both channels carry full reporter-ion signal and cannot be omitted as unused), NO public source (paper PMC10618100, correction PMC10618081, Supplementary Fig 10a, Supplementary Tables 8-9, or any MassIVE MSV000090257 file) documents the anatomical tissue or sample/pooling preparation loaded into reference channels TMT130C and TMT131 (rows 161-200). The independent adversarial review explicitly failed asserting 'hippocampus' on rows 161-200 as unsupported-value, while setting characteristics[organism part] to 'not available' (honest under SDRF v2.0.0) deterministically triggers the sdrf-tools rules organism-part BLOCKER requiring the dataset to be routed to sandbox/manual curation pending depositor confirmation of the TMT 10-plex channel preparation record.

Unblock: Depositor confirmation supplying the missing channel/sample mapping or metadata correction.

## Checked

- `https://massive.ucsd.edu/ProteoSAFe/proxi/v0.1/datasets/MSV000090257` (repository)
- `https://datasetcache.gnps2.org/datasette/database/filename.json?dataset=MSV000090257` (data-repository)
- `https://doi.org/10.1038/s41380-023-02129-5` (publication)
- `https://static-content.springer.com/esm/art%3A10.1038%2Fs41380-023-02129-5/MediaObjects/41380_2023_2129_MOESM1_ESM.docx` (supplementary)
- `https://static-content.springer.com/esm/art%3A10.1038%2Fs41380-023-02129-5/MediaObjects/41380_2023_2129_MOESM15_ESM.zip` (supplementary)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000090257/result/DTASelect-filter.mzid` (search-output)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000090257/ccms_result/DTASelect-filter.mzTab` (search-output)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000090257/ccms_parameters/params.xml` (repository)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000090257/other/DTASelect-filter.txt` (search-output)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000090257/search/` (raw-file)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000090257/peak/` (raw-file)

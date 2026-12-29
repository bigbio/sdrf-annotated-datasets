# PXD044391

Reason: no-channel-map. Six strains (wild type, get1, get2, get3, get4, get5 deletions) in triplicate were labelled with TMTpro 18-plex, but no source that could be read says which reporter channel holds which strain replicate. The text refers to the sample order in Figure 1A, which was not retrievable; the supplementary tables were not retrievable; the web application labels samples by strain and replicate number only.

Unblock: Obtain the TMTpro 18-plex channel-to-sample assignment from Figure 1A or Supplementary Tables S1-S3 of doi:10.1002/pmic.202300303 (a person can open them in a browser), or from the submitter.

## Checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD044391 (50 raw files and mzIdentML files; no design or sample sheet).
- Paper text (author manuscript): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11045664
- Supplementary files: PMC (reCAPTCHA), Wiley (browser challenge), Europe PMC (not open access). None read. Europe PMC figure image: refused (403).
- PMC open data bucket: https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC11045664 (text and XML only).
- Authors' web application: https://wren.hms.harvard.edu/GetYeast/ (bar plot labels wild type and get1-get5, replicates 1-3; no channels).
- Raw headers of ea11842.raw and ea11896.raw: no sample or channel names.
- mzIdentML (first 200 kB of ea11842_G4_fin.mzIdentML): no sample map seen; only part of the file was read.

## Notes for a later annotation

- One 18-plex set, 24 fractions, each run with two FAIMS CV sets (-40/-60/-80 and -30/-50/-70 V): 48 files in the design. The deposit holds 50 raw files; ea11843_20221111160915.raw and ea11883_20221114062758.raw are extra acquisitions whose role needs checking.
- The paper states a UniProt download of March 2023, while the mzIdentML names a 2020-07-16 FASTA.

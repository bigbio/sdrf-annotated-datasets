# PXD069737 — TMT sample map required

The [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD069737)
deposits eight RAW fractions, eight matching mzML peak files, a FASTA file,
and one mzTab result. Its sample protocol says calmodulin pull-downs from rat
left ventricles were TMT-labeled, pooled, and split into eight high-pH
fractions. The data-processing text says five normal and five diabetic samples
were analyzed.

The deposited mzTab identifies ten TMT assays (126, 131, 127C, 128C, 129C,
130C, 127N, 128N, 129N, 130N), each referenced by all eight RAW fractions.
Its study-variable descriptions are only `CaM_1` through `CaM_10`; they do not
identify which channel is normal or diabetic, nor which sample corresponds to
an 8-week or 24-week group. See
`annotations/evidence/PXD069737/mztab_metadata.txt` and the accession-checked
PRIDE project and file records alongside it.

An SDRF would need one row per channel and fraction, but assigning disease
status, treatment stage, and biological replicate to those 80 rows would
require a channel-to-sample key. No such key appears in the deposited project
protocol or mzTab metadata inspected here. Request the TMT channel map or an
equivalent sample sheet from the submitters before annotating this accession.

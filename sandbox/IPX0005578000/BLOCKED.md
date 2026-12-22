# BLOCKED: IPX0005578000 (PXD038739) — iTRAQ 4-plex channel → sample map does not exist

No SDRF is deposited for this dataset. A valid SDRF cannot be written from the deposited
evidence because the samples are iTRAQ 4-plex labelled and nothing in the deposit maps a
channel to an N-level sample.

## Deposit

- Subproject IPX0005578001, "Proteomic dissection in N-treated roots of poplars".
- 30 Thermo `.raw` files: `P15421_1_F1..F10.raw`, `P15421_2_F1..F10.raw`, `P15421_3_F1..F10.raw`
  (3 stems x 10 fractions, Q Exactive).
- Search outputs `P15421.pep.pep.xml` (75 MB) and `P15421.prot.xml` (42 MB).
- Project description: roots of *Populus x canescens* saplings treated with low, normal or high N.

## Blocker

`P15421.pep.pep.xml` records the Mascot search settings explicitly:

- static: Carbamidomethyl (C), **iTRAQ4plex (K)**, **iTRAQ4plex (N-term)**
- dynamic: Oxidation (M), **iTRAQ4plex (Y)**
- processing node 4 is a **Reporter Ions Quantifier** with quantification method
  "iTRAQ 4plex (Thermo Scientific Instruments)".

So every run is iTRAQ 4-plex labelled, and `comment[label]` must name exactly one channel per
row (`iTRAQ114` … `iTRAQ117`). The deposit contains no channel assignment:

| source checked | result |
|---|---|
| subproject XML `IPX0005578001.xml` | no SampleList, no sample names, no channel map |
| `P15421.pep.pep.xml` | search settings and PSMs only; no quantitation block / channel values in the header region read; no sample names |
| `P15421.prot.xml` | protein groups only, no design file |
| PRIDE/iProX record | title, description, sample/data-processing protocol; no design table |
| data processing protocol | Mascot settings; no plex composition |

The design also cannot be inferred from the file names: `P15421_1..3` could be the three N
levels, or three biological replicates of one level (the protocol says "three biological
replicates for each treatment"), or three 4-plex experiments. Assigning channels (114-117) to
low/normal/high N would therefore be fabrication, the error the multiplexed-dataset screen
(`docs/metascreen`) exists to prevent.

## What is verified

- 30 runs = 3 stems x 10 fractions; fractions are named F1-F10 in the raw file names.
- Organism *Populus tremula x Populus alba* (NCBITaxon 80863) per the subproject species list;
  project description uses the hybrid name *Populus x canescens* (same cross).
- Organism part: root (title and description).
- Q Exactive (MS:1001911) per subproject metadata.
- Trypsin, Carbamidomethyl (C), Oxidation (M), iTRAQ4plex (K/N-term/Y), 20 ppm precursor,
  0.1 Da fragment, from the Mascot settings in the pepXML.
- 10 fractions per stem, HCD stated in the sample-processing protocol at NCE 30.

## Incidental discrepancy

The pepXML `spectrum_query` elements report `activation_method="CID"` while the
sample-processing protocol states HCD spectra were acquired at 17 500 resolution, NCE 30.
Whoever revisits this should confirm the activation from a raw method before annotating
`comment[dissociation method]`.

## Unblock

A channel-to-sample key (which iTRAQ channel holds low / normal / high N, and which stem is
which replicate), e.g. a Proteome Discoverer study file or an experimental design table.

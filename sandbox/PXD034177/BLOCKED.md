# PXD034177 annotation blocked (no instrument files deposited)

PXD034177 is a label-free secretome study of mouse pancreatic stellate cells in caerulein-induced chronic pancreatitis, comparing Nox1-competent with Nox1-null mice (PMC9906081, PMID 36777508).

**Why it is blocked.** The deposit has no mass spectrometry data files. All 12 files are Excel workbooks (METADATA, QUANT, five `sample-RAW` and five `SEARCH` tables); the files typed as RAW are protein ratio lists. An SDRF row must name the data file it describes in `comment[data file]`, and there is none, so no valid SDRF can be written.

**Already verified, for a future SDRF:**
- **Organism and cells:** *Mus musculus*, pancreatic stellate cells.
- **Groups:** C57BL/6 (Nox1-competent) and B6.129X1-Nox1tm1Kkr/J (Nox1-null); caerulein for 7 weeks.
- **Instrument:** Orbitrap Fusion, data-dependent acquisition, CID at 30%.
- **Search:** Proteome Discoverer 1.4, 10 ppm precursor and 0.6 Da fragment tolerance, Carbamidomethyl (C).
- **Quantification:** label free, spectral counts.

**To unblock:** the original `.raw` files deposited in PRIDE or another public repository, with file names that can be matched to the samples.

# PXD033367 annotation blocked

PXD033367 is a label-free DDA study on a TripleTOF 5600+ of ancient Egyptian leather. It covers 10 archaeological samples from the Metropolitan Museum of Art and 18 model reference leathers from the Leather Conservation Centre, Northampton. The references are goat, sheep, deer, bovine, camel, cobra, crocodile and ostrich. The paper is Elnaggar et al., Herit Sci 10:182 (2022), doi:10.1186/s40494-022-00816-0, with no PMCID. Its Availability section cites PXD033367, but the PX record still says "publication pending".

The deposit has 28 `.wiff` (+ `.wiff.scan`) runs, `210518-Sample_{1..23}`, `19-3`, `24-3`, `25-23`, `31-73` and `31-98`, plus mgf and PeptideShaker `.cpsx` files. 28 = 10 + 18, so it is likely one run per sample, even though the paper says "samples were run twice".

The run → sample/species key is not available from any source I could read:
- **Paper body:** it names only six ancient IDs (5261, 19.3.10, 25.3.223, 31.3.73, 24.8f, 31.3.98) and the reference "Sample #3" (goat). The per-sample identities (which run is which reference species, and which of `Sample_1..23` are archaeological) are only in Additional file 1 (`40494_2022_816_MOESM1_ESM.xlsx`).
- **Additional file 1:** WebFetch is refused by robots. Downloading it through the browser needs the user's permission, which this subagent cannot get.
- **Zenodo 7143692:** this is a single `Supplementary 2.rar` (17 MB), not opened. Zenodo 7143600 lists a `210518-Sample 25-23.txt` only.
- **PRIDE API / FTP:** not attempted beyond PROXI (down today per the brief). The PROXI file list was re-derived (`scratch/PXD033367/wiff_files.txt`).

Without the key, `characteristics[organism]` and the sample identity of each run would be guessed. The organism is the actual research question (species identification), so no SDRF is emitted.

**Recoverable when unblocked:**
- Urea lysis, DTT 200 mM / IAA 1 M, trypsin 30:1 in solution, no fractionation.
- TripleTOF 5600+ (MS:1002584), DDA top-40, MS1 400-1250 m/z, MS2 170-1500.
- Search: 20 ppm / 10 ppm (X!Tandem). Carbamidomethyl C fixed. Oxidation M, Acetyl protein N-term + K, and Pyro-carbamidomethyl C variable.
- The ancient samples need organism "not available"-style handling (unknown species is the question).

**To unblock:** read Additional file 1 (the user or main agent downloads the xlsx from https://static-content.springer.com/esm/art%3A10.1186%2Fs40494-022-00816-0/MediaObjects/40494_2022_816_MOESM1_ESM.xlsx). Check whether its sample numbers match the `210518-Sample_N` file tokens.

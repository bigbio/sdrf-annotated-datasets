# PXD008384 — blocked (NordicSDRF israel-smallest-20)

**Status:** blocked; no SDRF approved.

Tracker status: evidence review: replicate key pending

## Evidence note

# PXD008384: two secretome runs, replicate relationship unresolved

The [PRIDE record](https://www.ebi.ac.uk/pride/archive/projects/PXD008384) deposits two spectra, `Fozzie_20160224_GA_Lee_SEC_1.raw` and `_2.raw`, and one combined MaxQuant search archive. Its protocol and the [study](https://doi.org/10.1186/s12915-020-00893-2) identify the material as conditioned medium from MDA-MB-231HM breast cancer cells, analyzed label free. The suffixes `1` and `2` do not identify whether the runs are separate biological cultures, technical injections, or fractions. The manuscript says technical replicates were averaged *if conducted*; it does not identify these two files as such.

The project’s structured `blood serum` and `Q Exactive` fields conflict with its protocol, which describes cell-conditioned medium on a Q Exactive Plus. A unique source/biological-replicate or fraction assignment for the two files needs the deposited MaxQuant experimental design or an equivalent run key. The `MDA-MB-231HM` subline also has no exact Cellosaurus match in the local lookup; `CVCL_0062` identifies its parent MDA-MB-231 and should not be assigned to the subline as if exact.

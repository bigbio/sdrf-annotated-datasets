# Not annotated: IPX0006980000 (PXD044843)

The deposit contains 54 MGF peak lists (three conditions x three replicates x six fractions)
plus MaxQuant text output; there are **no vendor raw files**.

`comment[data file]` must name a vendor raw (`.raw`/`.d`/`.wiff`). A peak list (`.mgf`) may not be
used: it is a processed product, and a downsteam pipeline cannot reprocess it. Annotating the MGF
files would validate but point at unreprocessable inputs, so no SDRF was produced.

Documented and ready to encode once raw data exist: Trametes hirsuta AH28-2; label-free;
MaxQuant 1.5.3.17 (20 ppm first / 6 ppm main search); trypsin <=2 missed cleavages;
carbamidomethyl (C) fixed; methionine oxidation variable; conditions CONTROL / COPPER /
O-TOLUIDINE, 3 replicates, 6 fractions each. See `PXD044843.report.md`.

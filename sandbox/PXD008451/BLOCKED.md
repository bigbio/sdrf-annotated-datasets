# PXD008451 annotation blocked

PXD008451 (HeLa monopolar vs bipolar cytokinesis phosphoproteomics, Karayel et al., Sci Rep 2018, PMID 29396449, DOI 10.1038/s41598-018-20231-5, Koc University) is a three-label dimethyl (CH2O / CD2O / 13CD2O) study, with SCX fractionation and TiO2 phosphopeptide enrichment, on a Q Exactive. The PX record lists about 190 deposited `.raw` files (prefixes `AP_20140214/0509/0512/0520/0521_HeLa_SCX*` and `OK_20160409/20160426_Cyto_PH|PL_SCX_largescale*`, with `_FT`, `_2`, `_3`, `_rep2`, `_rep3`, `_rep_02`, `_rep1` suffixes) plus two search-result xlsx files.

The run -> sample/label map is not available:
- **Paper (nature.com full text):** states cell-cycle experiment = monopolar cytokinesis light, interphase medium, mitosis heavy; the monopolar-vs-bipolar experiment = 2 biological replicates with heavy/light swapped, 2 technical replicates each, 10 SCX fractions. It never mentions the file-name prefixes, dates, `PH`/`PL`, `FT`, `pool` or the `_2/_3/_rep*` suffixes, so no file can be assigned to an experiment, replicate or label arrangement from stated evidence. Fraction count of the cell-cycle SCX-HPLC experiment is not stated (files run F01-F40).
- **Deposited search outputs:** only `MonopolarvsBipolar_PD_search_results.xlsx` and `Interphase_Mitosis_MonopolarCytokinesis_PD_search_results.xlsx` (not readable in this environment; no raw headers or msf/mqpar deposited).
- **PX record:** no sample table. Its `datasetHistory` block carries another dataset's history (PXD014806, axolotl, SYNAPT), so the record has contamination and was not used.
- Reading `PH` = heavy-monopolar and `PL` = light-monopolar would be a guess; a wrong guess is validator-clean and silently flips every ratio.

Search parameters (paper): Proteome Discoverer 1.4 + Mascot 2.5.1, Swissprot human 2014_08, 20 ppm / 0.05 Da, trypsin 2 missed cleavages, carbamidomethyl fixed, dimethyl labels + oxidation M + phospho STY variable; not verified against a deposited search file.

**Evidence checked:** ProteomeCentral PROXI record (`/api/proxi/v0.1/datasets/PXD008451?resultType=full`, full file list); PRIDE FTP directory listing (first part); nature.com article text (two passes). Scratch: `/home/claude/turkey1/scratch/PXD008451/` (no payload saved; the browser page cannot be piped to the shell).

**To unblock:** the file -> experiment/replicate/label table from the authors (meaning of PH/PL, FT, pool, `_2/_3`, `_rep*`, and which AP_ date maps to which experiment), or the contents of the two PD search-result xlsx files (sample/label columns), plus an exact file tally.

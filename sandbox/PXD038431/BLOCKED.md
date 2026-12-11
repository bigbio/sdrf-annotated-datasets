# PXD038431 — annotation blocked

## Blocking issue

This is a hydrogen-deuterium exchange (HDX-MS) deposit: Donald et al., Biosci Rep 2023;43:BSR20231295, PMC10611921, on YY1 alone and bound to DNA. It holds 34 SCIEX TripleTOF 6600 `.wiff` runs and two HDExaminer projects (`FOXP2.hdx`, `YY1_08-09-2021.hdx`). Three problems prevent a faithful SDRF.

1. **Undefined sample codes.** 28 runs follow the paper's design: YY1 apo and YY1-DNA at 15, 600 and 3600 s in triplicate, DDA peptide-mapping runs (`yy1_new_*`, `YY1_DNA_map_*`), and fully deuterated controls (`*_Full_*_Prelabeled`). Six runs carry codes no source defines:
   - `FOX_P2_H_1/3_5B_10`: the paper reports no FOXP2 HDX experiment.
   - `yy1_5B_2/3_10`: "5B" is unexplained.
   - `NFL_DNA_Full_1/2_Prelabeled`: the protein "NFL" is unexplained.
2. **No SDRF representation for the HDX design.** The labelling runs are MS1-only ("for deuterium labelling only a precursor scan was collected"). The experimental variables (D2O labelling time, apo vs DNA-bound state, deuteration controls) have no template columns. The data cannot be reprocessed by a proteomics identification pipeline such as the convert-openms/quantms path the campaign targets.
3. **No identification search parameters.** Peptide identification used PEAKS Studio 6. No PEAKS project or parameter export is deposited, so modifications and tolerances would come only from prose. The paper states only pepsin digestion (Poroszyme column), not search settings.

## Sources checked

- PRIDE record and file listing (`annotations/evidence/PXD038431/`)
- Paper full text, including Table 1 (HDX-MS conditions: apo/DNA-bound, 90% D2O, 15/600/3600 s, 3 biological replicates, fully deuterated controls)
- Deposited `FOXP2.hdx` (4.3 MB, downloaded) and the first 3 MB of `YY1_08-09-2021.hdx`. Both are compressed binary HDExaminer projects with no readable run or protein names.

## Evidence needed

A run sheet defining the `5B`, `FOX_P2_H` and `NFL` runs, the PEAKS search settings, and an agreed SDRF convention for HDX-MS (labelling time and state columns). Alternatively, annotate only the 28 YY1 runs once such a convention exists.

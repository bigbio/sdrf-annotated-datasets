# IPX0012351000 (PXD065301) — annotation scope

One iProX accession, **three acquisitions in three subprojects**, therefore three SDRFs:

| file | rows | acquisition |
|---|---|---|
| `IPX0012351000.sdrf.tsv` | 7 | Bruker timsTOF Pro `MS:1003005`, DDA PASEF, 20 eV;59 eV ramp, subproject 1001 |
| `IPX0012351000-IPX0012351002.sdrf.tsv` | 2 | Q Exactive `MS:1001911`, HCD 27 NCE, subproject 1002 |
| `IPX0012351000-IPX0012351003.sdrf.tsv` | 1 | Q Exactive HF-X `MS:1002877`, HCD 28 NCE, subproject 1003 |

The split is by acquisition, decided from the raw headers (different instrument model and method
per subproject), not from the subproject titles. The ten deposited vendor runs are claimed exactly
once across the three files, with no overlap.

## Notes

- The timsTOF runs are the seven `.d` members of the deposited `raw data.zip`; `comment[data file]`
  names the archive member (`raw data.zip/<run>.d`), following the merged precedent
  `datasets/PXD069117`. The archive itself is not claimed as a separate row.
- The subproject 1001 sample map (ordinals 1–7 → WT1-3, CKO1-4) is read from the deposited
  `上机对照表.xlsx`; the four CKO runs are four distinct animals, so `factor value[genotype]`
  carries WT 3 / CKO 4.
- Subproject 1003 is a single anti-SOX4 immunoprecipitation with no IgG control, so that file has
  no factor (the CI `no_factor_value` advisory is expected). Its `GlyGly UNIMOD:121` variable
  modification on K is the ubiquitin remnant and is taken from the deposited Proteome Discoverer
  export.
- `MS:1002864` appears in all three subproject records and is overridden wherever a deposited
  search-parameter record or named-setting prose exists; Met-loss is named nowhere and is not
  declared.

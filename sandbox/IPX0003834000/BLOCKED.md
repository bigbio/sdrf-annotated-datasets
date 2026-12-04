# Partial coverage: IPX0003834000 (PXD040711)

Rabbit oocyte/fibroblast proteomes. The six iProX subprojects each store one Bruker `.d`
acquisition as its individual member files (`analysis.tdf`, `analysis.tdf_bin`,
`hystar.method`, `microTOFQImpacTemAcquisition.method`, ...), not as a `.d` folder or archive,
so no `.d` name exists as a literal repository file entry.

**Annotated (4 runs).** IPX0003834006 (oocyte 3) and IPX0003834007/008/009 (fibroblast 1-3)
record a full `.d` path in their SampleInfo.xml; `comment[data file]` is that `.d` name and
`characteristics[cell type]` / `factor value[cell type]` distinguish oocyte vs fibroblast.

**Not annotated (2 runs).** IPX0003834004 and IPX0003834005 carry byte-identical SampleInfo
(same `SampleID` `G9056LQB2_ovum_1`, same `Position` `Slot1:33`, same parent `DataPath`, no
`.d`), so their run identity cannot be established; naming them would invent a run.

**Instrument.** The subproject metadata and XML say Q Exactive Plus, but every deposited run
consists of Bruker timsTOF members and a Q Exactive cannot write `.d` data, so
`comment[instrument]` is timsTOF Pro and the conflict is documented.

Validation: `parse_sdrf validate-sdrf` (ms-proteomics, vertebrates, OLS cache) exit 0;
`sdrf-tools structure` OK; `check --offline` CLEAN; `score` 100/100; file mapping verified
against the six persisted SampleInfo.xml files. Independent review PASS (sandbox-level).

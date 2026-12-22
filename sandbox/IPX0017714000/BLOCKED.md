# IPX0017714000 (PXD079759) — BLOCKED

- iProX: IPX0017714000 — https://www.iprox.cn/page/project.html?id=IPX0017714000
- ProteomeXchange: PXD079759 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD079759

## Status

**BLOCKED — no SDRF generated.** Each condition is represented by two files that appear to be the
same acquisition stored twice, and no replicate structure or channel map is documented.

## Dataset

Comparative phosphoproteomic profiling of apoptosis, necroptosis and ferroptosis in HeLa cells.
Three subprojects, each with two RAW entries:

- IPX0017714002 apoptosis: `HFX2_FFRA22H001288-1A-----.raw`, `HFX2_FFRA22H001288-1A.raw`
- IPX0017714003 feroptosis: `HFX2_FPEP21H003465-1A.raw`, `HFX2_FPEP21H003465-1A_20211029231434.raw`
- IPX0017714004 necroptosis: `HFX7_FFRA22H004582-1A.raw`, `HFX7_FFRA22H004582-1A_20220914131817.raw`

## Why it is blocked

1. **The two files per subproject look like duplicates, not replicates.** In each pair the second
   name is the first name plus a re-export marker (`-----`, `_20211029231434`, `_20220914131817`);
   nothing states whether they are technical duplicates, separate injections, or distinct samples.
2. **No replicate structure is stated.** The project describes three death modes in HeLa cells but
   gives no biological replicate count, no sample sheet and no channel map, so no row can be given a
   defensible replicate or sample identity.
3. **No protocols and no publication.** Both experiment and informatics protocol fields are empty and
   PROXI links no publication, so nothing outside the file names can resolve the design.

## What would unblock it

A sample sheet stating what each of the six files is (duplicate, injection, replicate or condition),
the replicate count per death mode, and the search/modification settings.

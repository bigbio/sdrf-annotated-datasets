# BLOCKED: IPX0009630000 (PXD072783) — no protocol, sample metadata or enzyme

No SDRF is submitted. The iProX subproject (IPX0009630005) has:
- `experimentprotocol: null`, `informaticsprotocol: null`, empty modification/tolerance fields,
- no sample sheet, no summary, no publication found for the title,
- 12 raw files whose names only carry A/B/C group tokens (`Hf19ZHJ_A1_1` … `C4_12`), plus a Spectronaut `.sne`.

An independent review of a minimal draft failed the required `comment[cleavage agent details]` column:
no source states a digest enzyme and the column permits only `not applicable` (not `not available`), while
asserting "not applicable" would falsely claim no digestion. Sample material, disease, treatment and group
membership are equally unavailable.

## Unblock

Protocol text or a sample sheet (material, groups, diet/drug design), the digestion enzyme from the
Spectronaut `.sne` or search settings, and the group → raw file mapping.

# IPX0014787000 / PXD072326 — annotation scope (3 of 4 subprojects)

**Annotated here (three files):**
- `IPX0014787000.sdrf.tsv` — subproject 1, 2 rows: HA-SNX18 bait vs IgG control (IP-MS)
- `IPX0014787000-IPX0014787002.sdrf.tsv` — subproject 2, 6 rows: Con1–3 (Cet-AETAC) vs R1–3 (control)
- `IPX0014787000-IPX0014787004.sdrf.tsv` — subproject 4, 6 rows: DR (Cet/Bev-AETAC) vs FR (control)

All three are Q Exactive HF (`MS:1002523`, from raw headers reading `Q Exactive HF - Orbitrap MS`),
label free, DDA, HCD `MS:1000422` at 28 NCE, Trypsin/P `MS:1001313` from the deposited search
parameters, with CAM / Oxidation / Acetyl / Deamidated taken from that same search-parameter text
(the repository `MS:1002864 "No PTMs"` is stale for these).

**NOT annotated (pending):** subproject **IPX0014787003** — 6 of the deposit's 20 raws. It is a
**Bruker timsTOF DDA-PASEF** acquisition, proven from its `.d/SampleInfo.xml`
(`DDA PASEF-standard_1.1sec_cycletime_0.75-1.4mobi_10k tar-1k thre.m`, `D:\Data\raw\24040107_DBD_LFQ_tims`),
so the boilerplate "Q Exactive HF" prose does not apply to it and must not be copied onto it.

## Why subproject 3 is not done yet

`comment[instrument]` has no legal reserved word, so the timsTOF model (Pro `MS:1003005` /
Pro 2 `MS:1003230` / HT `MS:1003404`) and the PASEF collision energy must come from the raw
`analysis.tdf` `GlobalMetadata`. The download host served one window on 2026-12-15 at 12:12
(zip tail + `SampleInfo.xml`) and then stalled on HTTPS, HTTP:80 and FTP from 12:13 to 13:24
(the third host outage of the day). Writing an instrument without that read would be a guess,
so the file was not written.

## Unblock — inputs are already staged

`scratchpad/IPX0014787000/` holds `samples_sub3.tsv`, `files_sub3.json`, `make_technical_sub3.py`,
`make_manifest_sub3.py`, `fetch_tdf_prefix.py` (pulls `GlobalMetadata` from a 1.5 MB compressed
prefix) and `fetch_tdf_resume.py`. Finishing subproject 3 is a resume, not a redo: read the TDF
metadata, set the instrument and CE, build from those tables, validate.

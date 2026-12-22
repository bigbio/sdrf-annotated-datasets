# IPX0018753000 — pending evidence (resume recipe)

The annotation is complete and delivered; **one corroborating artifact was not read** because
`download.iprox.cn` refused connections for that object (TLS handshake timeouts across repeated short
Range requests, HEAD and GET, Python and curl, 45–200 s connect timeouts). Every other artifact of the
deposit was read during working windows.

## What is missing

`XD004LPST.zip` → member `XD004LPST/XD004LPST.pdStudy` (the Proteome Discoverer study of the **H1975
phosphoproteome** arm). Its search configuration was substituted by the sibling `JD014LPST.pdStudy`
(A549 phosphoproteome arm): 7 modifications, 10 ppm / 0.02 Da, Trypsin (Full). This is disclosed in
`IPX0018753000-phosphoproteome.evidence.json` → `limitations`, in the report ("Values a reviewer should
attack" #7) and in `status.json`.

Rows affected: the two `XD004LPST_H1975*.raw` rows of
`datasets/IPX0018753000/IPX0018753000-phosphoproteome.sdrf.tsv`. No other column in either SDRF rests on
an unread artifact.

## Resume recipe

1. Read the central directory (ASCII zip, stored + deflate members; no encryption):
   ```bash
   curl -sS -r <size-131072>-<size-1> \
     https://download.iprox.cn/IPX0018753000/IPX0018753001/XD004LPST.zip -o tail.bin
   ```
   Parse the EOCD (`PK\x05\x06`) and the central-directory entries (`PK\x01\x02`) to get `lhoff`, `csize`,
   `usize` of `XD004LPST/XD004LPST.pdStudy` (the JD014LPST one is 17,559 compressed / 176,332 bytes).
2. Read the 30-byte local header at `lhoff`, then `csize` bytes at `lhoff + 30 + name_len + extra_len`,
   and inflate with raw deflate (`zlib.decompressobj(-15)`). The scratch helpers that did this for the
   other three archives are `scratchpad/IPX0018753000/member.py` and `zipget.py`.
3. Compare with `JD014LPST.pdStudy` (`scratchpad/IPX0018753000/paras.py`):
   - If the *Sequest HT* node matches (Trypsin (Full), 10 ppm, 0.02 Da, Carbamidomethyl StaticModification1,
     Oxidation / Deamidated / Phospho / Acetyl / Met-loss / Met-loss+Acetyl dynamic), nothing changes:
     delete the limitation sentences from the manifest, report and `status.json` and re-track the file.
   - If it differs (e.g. Deamidated absent, or a different tolerance), edit
     `scratchpad/IPX0018753000/technical_lpst.tsv`, rebuild with `sdrf-tools build` and re-validate —
     never edit the SDRF.
4. Re-run `parse_sdrf validate-sdrf`, `sdrf-tools structure|check --offline|score`, `convert-openms`,
   `ci/sdrf_review.py`, then `manifest-coverage` and `review-gate track`.

The host flaps: keep Range reads small, retry, and keep every byte; `download.iprox.org` is dead and is
not a fallback.

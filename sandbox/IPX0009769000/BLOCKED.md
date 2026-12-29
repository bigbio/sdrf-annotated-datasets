# IPX0009769000 (PXD056209) — BLOCKED

- iProX: IPX0009769000 — https://www.iprox.cn/page/project.html?id=IPX0009769000
- ProteomeXchange: PXD056209 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD056209

## Status

**BLOCKED — no SDRF generated.** The raw data are deposited as 7z volumes that the record does not
enumerate and that cannot be opened from the deposit.

## Dataset

Lysine acetylome of *Bacillus altitudinis* 6ww6 under salt stress. Three treatments prepared in
triplicate: CK (LB), AT (LB + 0.1 mM NaOH, pH 10) and ST (LB + 11% NaCl). Subproject IPX0009769003
holds `F.7z` (RAW), `FA328LPAc.7z` (RAW) and `search.zip` (SEARCH).

## Why it is blocked

1. **No run-level names.** The acquisition data are two 7z archives (`F.7z`, `FA328LPAc.7z`) with no
   individual file entries in the iProX or PROXI records, so no SDRF row can name a deposited run.
2. **The archives are incomplete multi-volume parts.** The 7z signature headers declare next-header
   offsets of 6,343,990,870 and 31,552,655,284 bytes against deposited sizes of 551,747,584 and
   484,474,880 bytes, i.e. the header lies beyond the deposited file: these are volumes of a larger
   multi-volume archive whose remaining volumes are not deposited, so the member list cannot be read.
3. **No accession-level fallback.** `search.zip` (1.68 GB) is the only other data entry and is not
   readable here at that size; the iProX protocol states no run names, and no publication is linked.

## Sources exhausted

- iProX subproject record (protocol, all file entries and sizes)
- 7z signature/end-header parsing by HTTP range requests on both archives
- PROXI record and the iProX project page

## What would unblock it

The remaining archive volumes (or the member list), or the MaxQuant/search tables naming the nine
runs and their treatment/replicate assignment.

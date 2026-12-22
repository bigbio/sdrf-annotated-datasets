# IPX0018753000 (PXD082121) — 梁锦程 tranche 2

- iProX: IPX0018753000 — https://www.iprox.cn/page/project.html?id=IPX0018753000
- ProteomeXchange: PXD082121 (declared by the coordinator; the deposit's own iProX XML carries an empty
  `ProteomeXchange accession number`, and PRIDE's v3 API returns 404 for PXD082121 — iProX-only deposit)
- Subproject: IPX0018753001 — "Proteomic and phosphoproteomic data of A549 and H1975 cells"
- Title: "Data from total proteomic and phosphoproteomic sequencing"
- Contact: Pengquan Zeng, Affiliated Cancer Hospital and Institute of Guangzhou Medical University
- 13 deposited files, 8 Thermo `.raw` runs (16.19 GB total), 4 Proteome Discoverer result archives

## Status

ANNOTATED — two SDRFs, one per acquisition/preparation arm:

| file | rows | content |
|---|---|---|
| `IPX0018753000.sdrf.tsv` | 4 | total-proteome (LFQ) runs |
| `IPX0018753000-phosphoproteome.sdrf.tsv` | 4 | phosphoproteome (LPST) runs |

## Why two files

`comment[modification parameters]` is a file-level constant. The two arms were searched with different
modification sets (the total-proteome Sequest HT configuration has Carbamidomethyl/Oxidation/Acetyl/
Met-loss/Met-loss+Acetyl and no phospho; the phospho arm adds phosphorylation), so a single file would
have asserted chemistry one half of the runs did not use. Splitting by preparation has repo precedent
(`datasets/IPX0001218000/IPX0001218000-phosphoproteome.sdrf.tsv`).

## Deposit defects found

1. The iProX metadata block contradicts the raw files: instrument dropdown `Q Exactive`, prose
   `Bruker timsTOF HT`, prose `DDA or DIA`; every raw header says **Orbitrap Exploris 480** with
   TopN HCD MS2 at 27 NCE (DDA). Raw headers used.
2. `ModificationList` = `MS:1002864` "No PTMs are included" while the deposited Proteome Discoverer
   study configures five modifications. The parameter record was used (search-output > repository field).
3. The knockdown target gene is redacted ("the target gene"), and no publication exists
   ("publication pending"), so the gene cannot be named.
4. FAIMS is used (two experiments per run, CV −45 V and −65 V) but ms-proteomics@1.1.0 has no column
   for it; recorded as a limitation only.
5. `XD004LPST.zip` could not be opened (TLS handshake timeouts on `download.iprox.cn` for that object);
   the phospho search configuration is read from the sibling `JD014LPST.pdStudy` and both XD004LPST raw
   headers confirm the same LPST acquisition method. Disclosed in the manifest limitations.

## Evidence and notes

- Report: `D:\github\sdrf-skills\annotations\iprox-liang\scratchpad\IPX0018753000\IPX0018753000.report.md`
- Manifests: `IPX0018753000.evidence.json`, `IPX0018753000-phosphoproteome.evidence.json` (same directory)
- Validation logs: `IPX0018753000.validation.txt`, `IPX0018753000-phosphoproteome.validation.txt`
- Extracted evidence (raw heads, `pdStudy` members, `InputFiles.txt`, `ResultStatistics.txt`) lives in the
  same scratchpad directory; `record.json` / `iprox_all.json` / `ipx_sub.xml` are the deposit record.

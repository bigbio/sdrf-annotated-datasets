# PXD034151 — BLOCKED

`PXD034151` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD034151)) is held in `sandbox/PXD034151/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Multiplexed TMT-6plex dataset with no recoverable channel-to-sample map anywhere across the repository, deposited search parameters/archives, publication, supplementary files, or external repositories. Specifically: (1) mqpar.xml extracted from S8357TQ_03_7.zip confirms TMT-6plex (TMT6plex-Lys126..131 / TMT6plex-Nter126..131, Reporter ion MS2, MaxQuant v1.5.2.8) across 9 raw files (S8357TQ_03_1.raw through S8357TQ_03_9.raw, fractions 1-9) with empty <experiments> tags and no sample-to-channel mapping; (2) search.zip contains only MaxQuant internal Andromeda binary index directories (sequences/peptides/modPeptides) with no combined/txt/ result tables (no proteinGroups.txt, summary.txt, or experimentalDesignTemplate.txt); (3) the origin publication (Zhou et al., Int. J. Mol. Sci. 2022, 23(11):6231; PMID:35682909, PMCID:PMC9181811) and its supplementary files (Table S1, Table S2, Figure S1, Figure 2) never specify which TMT126-TMT131 channel corresponds to Control (group B), L. monocytogenes 10403s (group D), or L. monocytogenes M7 (group F); and (4) missingness block analysis of Table S1 shows the 9 published samples (3 groups x 3 biological replicates) were distributed across three separate TMT-6plex sets ({B1,D1,F1}, {B2,D2,F2}, {B3,D3,F3}) alongside three unpublished/undisclosed groups (consistent with non-contiguous group letters B, D, F), while only a single 9-fraction plex (S8357TQ_03_1..9.raw) was deposited in iProX IPX0004473001.

## Public Sources Checked

- ProteomeXchange XML (https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD034151&outputMode=XML)
- iProX PROXI API (https://www.iprox.cn/proxi/datasets/PXD034151)
- iProX project JSONP API (IPX0004473000 via PMD009Controller/findByProjectId.jsonp)
- iProX subproject JSONP API (IPX0004473001 and IPX0004473002 via PMD009Controller/findBySubProjectId.jsonp, including experimentprotocol and informaticsprotocol)
- iProX subproject XML (https://download.iprox.cn/IPX0004473000/IPX0004473001/IPX0004473001.xml)
- Deposited raw archive directory listing & mqpar.xml extraction (https://download.iprox.cn/IPX0004473000/IPX0004473001/S8357TQ_03_7.zip -> 22 entries: mqpar.xml, 3 FASTAs, S8357TQ_03_1..9.raw and .index)
- Deposited search archive directory listing (https://download.iprox.cn/IPX0004473000/IPX0004473001/search.zip -> 39 entries, Andromeda binary indices only, no txt/ tables)
- Origin publication full text via Europe PMC (PMC9181811, PMID:35682909, DOI:10.3390/ijms23116231) and MDPI published PDF (ijms-23-06231.pdf)
- Publication Figure 2 (ijms-23-06231-g002.jpg) and Europe PMC supplementary archive (ijms-23-06231-s001.zip: Table S1 Protein identification and quantification by proteomics.xlsx, Table S2 PDF, Figure S1 PDF)
- Earlier bioRxiv preprint metadata/locations via Europe PMC (PPR179291), bioRxiv API, and OpenAlex (DOI:10.1101/2020.06.21.164061)
- OmicsDI record (https://www.omicsdi.org/ws/dataset/iprox/PXD034151)
- External repository & web searches: Zenodo API, Figshare API, GitHub API, ProteomeCentral PROXI search, and web search for PXD034151, IPX0004473000, IPX0004473001, S8357TQ, Keping Ye, Cong Zhou, 10403s, M7, and TMT channels 126-131
- Community SDRF corpus check (sdrf-tools curated PXD034151 -> no existing annotation)

## Files

- `sandbox/PXD034151/BLOCKED.md` — this note
- No SDRF was built (see reason above).

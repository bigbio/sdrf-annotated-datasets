# IPX0002769000 (PXD023863)

BLOCKED: the required search/digest parameters and the exact infection-time design are only in a
paywalled paper, and the deposited search outputs cannot be read. No SDRF is provided.

- iProX: IPX0002769000 — https://www.iprox.cn/page/project.html?id=IPX0002769000
- ProteomeXchange: PXD023863 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD023863
- Publication: Li M, Yang X, Masoudi A, Xiao Q, Li N, Wang N, Chang G, Ren S, Li H, Liu J, Wang H.
  *The regulatory strategy of proteins in the mouse kidney during Babesia microti infection.*
  Exp Parasitol 2022;235:108232. PMID 35227683, doi:10.1016/j.exppara.2022.108232 (closed access).
- Organism: Mus musculus. Organ: kidney. Acquisition (abstract/PX): DIA. Instrument (PX): Q Exactive HF.

## What is known

- 30 raw runs: `shen0-1..4`, `shen5-1..4`, `shen8-1..4`, `shen11-1..4`, `shen19-1..4` (4 runs per
  time point) and `shenjk-1..10` (10 runs). "shen" = kidney; "jk" plausibly jiankang (healthy);
  the numbers look like days post-infection.
- Project files: `20181014_185706_kidney_Report.xls`, `shenjk-proteins.xlsx`, `shenjk-.pdResult`
  (Proteome Discoverer outputs), plus an iProX subproject XML.
- The iProX subproject XML (IPX0002769003) declares Mus musculus, Q Exactive HF, and
  `ModificationList: No PTMs are included in the dataset` (MS:1002864). It contains no protocol,
  enzyme or sample-design text.

## Why blocked

1. **The paper is closed access.** Unpaywall/Europe PMC report `oa_status: closed`; there is no
   open full text. The Materials and Methods (digestion enzyme, modifications, mass tolerances,
   infection schedule, definition of the `shen0` group) are therefore unreadable.
2. **The required `comment[cleavage agent details]` cannot be verified.** The accessible record
   (PX XML, abstract, iProX subproject XML) never names an enzyme. Trypsin would be a guess, and the
   column has no "not available" sentinel (only "not applicable", which would be false).
3. **The group/time semantics are only filename-level.** Whether `shen0` is day 0 post-infection or
   a pre-infection baseline, and whether `shenjk` are uninfected controls, is not stated in any
   accessible source.
4. **The deposited search outputs cannot be read.** `shenjk-proteins.xlsx` and the large
   `.pdResult` would carry the search parameters, but the iProX file endpoint times out from this
   environment (the small subproject XML downloaded; the 336 KB xlsx did not).
5. The subproject XML says "No PTMs are included", while the abstract discusses phosphorylation;
   which runs are total-protein vs phospho is another unresolved point.

## Unblock

The paper's Methods, a readable `.pdResult` / `shenjk-proteins.xlsx` (search parameters), or an
author statement naming the enzyme, modifications/tolerances and the day/group design. Do not infer
the design or the enzyme from filename tokens alone.

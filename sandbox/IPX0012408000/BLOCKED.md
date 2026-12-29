# IPX0012408001 (PXD065476)

BLOCKED: the DARTS subproject has no protocol, no cleavage agent and no search parameters, and the
search output labels its two arms with names that do not match the run names. No SDRF is provided.

- iProX: IPX0012408000 — https://www.iprox.cn/page/project.html?id=IPX0012408000
- ProteomeXchange: PXD065476 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD065476
- Organism: Klebsiella pneumoniae subsp. pneumoniae NTUH-K2044. Instrument: Q Exactive Plus.

## Why blocked
1. The subproject is titled "DARTS raw data of Mitoquinone" but has no experiment or informatics
   protocol and no detail object naming a protease. DARTS depends on a non-specific protease
   (thermolysin, subtilisin or pronase depending on the protocol), and `sdrf-tools build` requires an
   explicit `comment[cleavage agent details]`; nothing in the deposit names it.
2. The Proteome Discoverer export (`mitoQ K2044 MCR-1 DART.xlsx`) labels its six abundance columns
   `Control` (F1-F3) and `N3` (F4-F6), while the raw files are `CCC-MCR-1..3` and
   `CCC-MCR-mitoQ-1..3`. The `N3` label has no documented relation to the mitoQ arm, so the group
   assignment cannot be confirmed from the results either.
3. No fixed/variable modifications, tolerances or search engine settings are deposited.

## What would unblock
- The DARTS protocol (protease, lysis/digestion conditions) and a sample sheet mapping the six runs to
  the control and mitoquinone arms.

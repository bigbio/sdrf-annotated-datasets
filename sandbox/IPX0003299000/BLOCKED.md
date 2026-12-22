# IPX0003299000 (PXD027685)

BLOCKED: the required search parameters and the mapping of the A/C/G/M run codes to biocrust
successional stages are not documented, and the deposited search outputs cannot be read. No SDRF is
provided.

- iProX: IPX0003299000 — https://www.iprox.cn/page/project.html?id=IPX0003299000
- ProteomeXchange: PXD027685 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD027685
- Organism (PX): soil crust metagenome (NCBI label: biocrust metagenome, NCBITaxon:1710357).
  Instrument (PX): Q Exactive. Publication: pending in PX.

## What is known

- 16 raw runs: `Bh09LQ_{A,C,G,M}{1..4}.raw` — four biocrust groups x four replicates, collected
  June 2018; plus `Bh09LQ_all.pep.xml` and `Bh09LQ_all.prot.xml` (Proteome Discoverer/SEQUEST
  outputs).
- iProX subproject XML (IPX0003299001): soil crust metagenome, Q Exactive,
  `ModificationList: No PTMs are included in the dataset`; no protocol text.
- A likely related paper exists: "Active metabolism and biomass dynamics of biocrusts are shaped by
  variation in their successional stage" (Sci Total Environ 2022; PMID 35339556,
  doi:10.1016/j.scitotenv.2022.154756). It is **closed access** (no PMC, Unpaywall closed). Its
  abstract reports four successional types (cyanobacteria, cyanolichen, chlorolichen,
  moss-dominated) sampled in summer and autumn in the southeastern Tengger Desert.

## Why blocked

1. **The A/C/G/M codes are not mapped to the four successional stages anywhere public.** The abstract
   names the stages but not the file letters; assigning them from order would be a guess.
2. **The required `comment[cleavage agent details]` cannot be verified.** No accessible source names
   the enzyme; the column has no "not available" sentinel, and "not applicable" would be false.
   Modifications/tolerances are likewise unavailable (the iProX XML only says no PTMs).
3. **The search outputs cannot be read.** `Bh09LQ_all.pep.xml` / `.prot.xml` would carry the
   enzyme/modifications/tolerances, but the iProX file API does not list them for download.
4. The paper is closed, so its Materials and Methods (digestion, search parameters, sample map)
   could not be read.

## Unblock

The paper's Methods or a sample sheet giving the A/C/G/M -> successional stage map, the digestion
enzyme and search parameters, or downloadable `pep.xml`/`prot.xml`. Do not infer the stage map from
the letter order.

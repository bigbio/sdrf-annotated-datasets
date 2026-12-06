# IPX0011701003 (PXD063303)

BLOCKED: the design (control-1..3 versus EHV-1-1..3) and the DIA acquisition are clear, but the
subproject records no digestion enzyme, no modification list and no search parameters. No SDRF is
provided.

- iProX: IPX0011701000 — https://www.iprox.cn/page/project.html?id=IPX0011701000
- ProteomeXchange: PXD063303 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD063303
- Organism: Oryctolagus cuniculus (RK-13 cells); the iProX species field carries the virus, Equid alphaherpesvirus 1.

## Why blocked
1. The six runs are DIA acquisitions of control and EHV-1-infected RK-13 extracellular vesicles (3 per
   arm), but the subproject has no experiment protocol and no `fixedModiVal`/`variableModiVal`/tolerance
   fields. `comment[cleavage agent details]` is required and nothing names the protease.
2. The only outputs are a Spectronaut directDIA protein-quantification workbook (not reachable at the
   deposited URL at the time of annotation), a rabbit FASTA and the XML; none documents digestion.
3. The species field (EHV-1) does not describe the sample organism; the rabbit host is only inferable
   from the FASTA, which would also need to be addressed.

## What would unblock
- The sample/digestion and search protocol (enzyme, modifications, tolerances) and confirmation of the
  host organism.

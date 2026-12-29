# IPX0005336000 (PXD037952)

BLOCKED: the four proximity-labelling/affinity subprojects each deposit four raw runs, but no
source states which run is the CheZ bait sample and which is the negative-control sample (or which
pair is replicate experiment 1 vs 2). No SDRF is provided.

- iProX: IPX0005336000 — https://www.iprox.cn/page/project.html?id=IPX0005336000
- ProteomeXchange: PXD037952 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD037952
- Publication: Jiang HW et al., *Specific pupylation as IDEntity reporter (SPIDER) for the
  identification of protein-biomolecule interactions.* Sci China Life Sci 2023.
  PMID 37059927, doi:10.1007/s11427-023-2316-2 (open access, PMC10103678).
- Organism: Escherichia coli (NCBITaxon:562). Instrument: Q Exactive Plus (all four subprojects).
- Title: side-by-side comparison of AP-MS, tri-functional affinity probe, BioID, PUP-IT and SPIDER
  to identify CheZ-interacting proteins.

## What is known

- Four subprojects, four raw runs each (16 total), all named `20220903-YP202227248-<code>.raw`:
  - IPX0005336007 BioID: `B1`, `B2`, `B11`, `B12`
  - IPX0005336008 PUP-IT: `P3`, `P4`, `P13`, `P14`
  - IPX0005336009 tri-functional Sulfo-SBED: `T9`, `T10`, `T19`, `T20`
  - IPX0005336010 SPIDER: `S5`, `S6`, `S15`, `S16`
- Each protocol names a bait/control pair: BirA-CheZ vs BirA (BioID), PafA-CheZ vs PafA (PUP-IT),
  Sulfo-SBED-CheZ vs Sulfo-SBED-BSA (tri-functional), biotinylated CheZ vs biotin (SPIDER).
- Project description: "Comparison of CheZ interactors' ratio of two replicate experiments using
  five different methods".
- Each subproject deposits exactly one Proteome Discoverer `.msf` (e.g. `B1.msf` for BioID), so the
  other three runs in each subproject have no deposited search output either.

## Why blocked

1. **No run → condition map.** The four runs per method are two pairs (likely two replicate
   experiments of bait + control), but the deposit, the protocols and the publication never state
   which member of a pair is the bait and which is the control, nor which pair is replicate 1.
   Assigning it from the run order (odd = bait, even = control, first block = replicate 1) would be
   a guess that inverts every ratio if wrong.
2. **The paper does not describe the experiment.** PMC10103678 mentions PXD037952 only in the data
   availability statement (as the side-by-side comparison); there is no per-run design table, and
   the methods describe SPIDER generally, not the CheZ comparison runs.
3. **The deposited search output cannot resolve it.** The `.msf` is a 2.9 GB Proteome Discoverer
   SQLite database whose embedded study definition names the samples only by run code
   (`20220903-YP202227248-B1` … `-B12`) with factor options `B1`/`B11`/`B12`; no bait or control
   label appears anywhere in it, and only one `.msf` per subproject is deposited.

## What would unblock it

- A run → (method, bait vs control, replicate experiment) table, or the Proteome Discoverer study
  design file listing the four samples per method with their factor values.

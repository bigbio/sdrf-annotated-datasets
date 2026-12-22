# IPX0004935000 (PXD036767) — BLOCKED

- iProX: IPX0004935000 — https://www.iprox.cn/page/project.html?id=IPX0004935000
- ProteomeXchange: PXD036767 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD036767

## Status

**BLOCKED — no SDRF generated.** The 20 deposited runs cannot be assigned to the 10 described samples
or to the before/during-surgery arms without guessing.

## Dataset

- **Title:** Transcriptomics and proteogenomic characterization and immune response reveal imbalanced
  hepatocellular carcinoma ecosystem induced by incomplete radiofrequency ablation
- **Subproject:** IPX0004935001 — 20 Bruker timsTOF `.d.zip` runs named by sample number
  (`7_Slot1-40`, `8_Slot1-41`, …, `28_Slot2-5`), plus MaxQuant `mqpar.xml` and `txt.zip`
- **Species:** *Homo sapiens*
- **Project description:** "5 pairs of HCC tissues with incomplete radiofrequency ablation before and
  during surgery, a total of 10 samples"

## Why it is blocked

- **Run count vs sample count.** The deposit holds **20 raw runs** but describes **10 samples**
  (5 before/during pairs). `mqpar.xml` lists 20 distinct experiment numbers (7–20, 23–28) with no
  fractions, and `txt.zip/summary.txt` has one experiment per run. No sample sheet, supplementary
  table or publication maps the runs to the described samples or to the paired arms.
- **No publication found.** The title/description could not be resolved to a paper in Europe PMC or
  Crossref, so the pairing and treatment/timepoint metadata cannot be recovered from Methods.
- **Instrument contradiction.** The data-processing protocol names a Q Exactive HF-X, while the
  deposit instrument field and the `.d.zip` vendor format indicate a Bruker timsTOF Pro; `mqpar.xml`
  is a timsTOF/PASEF MaxQuant configuration.

Assigning runs to samples would fabricate sample identity, so no SDRF is contributed.

## What would unblock it

A sample sheet, or the publication's Methods, stating which run number belongs to which patient,
tissue state (before/during surgery) and replicate.

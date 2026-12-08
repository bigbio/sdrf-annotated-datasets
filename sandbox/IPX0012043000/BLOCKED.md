# IPX0012043000 (PXD064278)

BLOCKED: the four runs are named only by FPEP serial and slot, and no source maps them to the A/B/C
(LUAD patient) and D (immunoprecipitation) samples used in the deposited quantitative table. No SDRF
is provided.

- iProX: IPX0012043000 — https://www.iprox.cn/page/project.html?id=IPX0012043000
- ProteomeXchange: PXD064278 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD064278
- Organism: Homo sapiens, lung. Instrument: timsTOF Pro (DIA-PASEF per the .d method).
- Publication: none linked.

## What is known

- Four `TIMS-TOF_FPEP250067629/630/631/632-1A_Slot1-24/25/26/27_…d.zip` runs.
- Project description: "Data ABC refers to LUAD patient and Data D refers to Immunoprecipitation data."
- The deposited `Pro_Pep.xlsx` has protein columns `A_1`, `B_1`, `C_1`, `D_1` — four samples.
- Range-reading a `.d` archive shows a `SampleInfo.xml` whose `SampleID` is the FPEP number only
  (`TIMS-TOF_FPEP250067629-1A`), no A/B/C/D, and a DIA-PASEF method.

## Why blocked

1. **No run → sample map.** The quantitative table is labelled A–D, but nothing ties A/B/C/D to the
   four FPEP runs; inferring it from slot order would be a guess.
2. **Two sample types in one design.** Three of the runs are LUAD tissue and one is an
   immunoprecipitation; without the run-level identity the treatment/group cannot be encoded.

## What would unblock it

- The run → A/B/C/D table (or the Proteome Discoverer/DIA-NN sample sheet) and the antibody/target
  of the immunoprecipitation sample.

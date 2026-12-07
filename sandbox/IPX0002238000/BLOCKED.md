# IPX0002238000 (PXD025813)

BLOCKED: the 164 runs are a method-optimization series whose replicate/fraction design is not
defined anywhere in the deposit or the accessible literature. No SDRF is provided.

- iProX: IPX0002238000 — https://www.iprox.cn/page/project.html?id=IPX0002238000
- ProteomeXchange: PXD025813 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD025813
- Organism: Homo sapiens (Hep3B / Hep 3B2.1-7, Cellosaurus CVCL_0326). Instrument: Q Exactive Plus
  (the iProX field says Q Exactive; the deposited raw headers say "Q Exactive Plus - Orbitrap MS").
- Publication: PMID 32891891, J Proteomics 2021;230:103965 — closed access (no PMC, no OA copy;
  Unpaywall/OpenAlex/Semantic Scholar all report closed). The Elsevier supplementary `mmc1.docx`
  contains only figure captions.

## Why blocked
1. The subproject has **no experiment protocol**, no sample table and no detail objects beyond the
   species; all design fields (`sampleVal`, `replicateVal`, `fractionVal`, `msDetails`,
   `subprojectExperiments`) are empty.
2. The run names define six preparation strategies (`TOTAL_ACN`, `TOTAL_ERLIC_ACN`,
   `TOTAL_ERLIC_HCl`, `TOTAL_HCl_50mM`, `Triscine_SDS_ACN`, `Triscine_SDS_HCl`) but the numbering
   does not carry one consistent design meaning:
   - in the ERLIC series `..._WB_1..30/25` the number is a **fraction**;
   - in the Triscine series `..._WB_1..12/16` the base number is a fraction of replicate 1, while
     `2_*` and `3_*` are replicate_fraction (with timestamped re-runs);
   - in the unfractionated `TOTAL_*_WB_1..4` runs the same token can only be a replicate index,
     because no separation step exists — so the identical `WB_N` token means fraction in one group
     and replicate in another;
   - stray runs (`..._WB_3` in both Triscine groups) and timestamped duplicates do not fit the pattern.
3. `characteristics[biological replicate]` is required (integer or pooled) and fraction identifiers
   drive quantification, so any SDRF would have to assert a biological/technical/fraction structure
   that no available source states. The paper that could resolve it is closed access.

## Sources exhausted
iProX project/subproject records and all fields; iProX and ProteomeXchange XML (no ProtocolList or
SampleList); the 164 deposited Proteome Discoverer Excel exports (protein tables only); raw-file
headers (instrument and 100-min DDA method only); Europe PMC/PubMed; Unpaywall, OpenAlex and Semantic
Scholar (no OA); Elsevier supplementary mmc1.docx (figure captions only).

## What would unblock
The sample sheet / experimental design table: for each raw file its preparation method, biological
replicate, fraction number and technical re-injection status. With that the 164 runs can be built
directly (Q Exactive Plus, DDA, trypsin, 20 ppm / 0.02 Da, oxidation and N-acetylation).

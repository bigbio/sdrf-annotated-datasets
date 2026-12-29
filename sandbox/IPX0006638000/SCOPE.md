# PXD044222 / IPX0006638000 — annotation scope

**Dataset:** "Performance evaluation of DeepRTAlign using 293T-E.coli mixture datasets"
(iProX subproject IPX0006638001). Paper: Liu Y et al., *DeepRTAlign*, Nat Commun 2023,
PMID 38081814 / PMC10713976. The paper calls this deposit **Benchmark-FC**.

**Annotated artifacts** (this directory holds the review inputs; the SDRFs live under `datasets/`):

| file | rows × cols | templates |
|---|---|---|
| `datasets/IPX0006638000/IPX0006638000.sdrf.tsv` | 15 × 38 as shipped (15 × 34 built here) | ms-proteomics@1.1.0, human@1.1.0, cell-lines@1.1.0 |
| `datasets/IPX0006638000/IPX0006638000-ecoli.sdrf.tsv` | 3 × 26 | ms-proteomics@1.1.0 |

**In scope.** All 18 deposited vendor `.raw` files, each claimed exactly once:
12 nano-flow HEK 293T + *E. coli* mixture runs (10 / 15 / 20 / 25 ng *E. coli* into 200 ng 293T,
3 technical replicates each) and 6 micro-flow runs (pure 10 µg HEK 293T and pure 10 µg *E. coli*
digest, one per instrument on three Exploris 480s).

**Out of scope.** `combined_protein.tsv` and `IPX0006638001.xml` are search metadata, not
`comment[data file]`. The paper's other benchmark deposits (IPX0006622000, IPX0006819000,
IPX0006820000, IPX0007319000) are separate datasets.

**Two files, not one.** The three pure *E. coli* runs cannot sit in a `cell-lines` file (the
column forbids `not applicable`) and there is no bacterial organism layer for a pure culture, so
they are annotated under `ms-proteomics` alone, following the repo precedent
`datasets/IPX0003690000/IPX0003690000-ecoli.sdrf.tsv`. One organism layer per file.

**Search settings.** No search-parameter file is deposited. Modifications (CAM C fixed, Ox M
variable, Acetyl protein N-term variable), trypsin, and 20 ppm / 20 ppm come from the paper's
DDA-analysis paragraph, which states them for every tool used; the PROXI `ModificationList`
(MS:1002864 "No PTMs") is stale against that prose. Instrument, HCD and NCE 28 are corroborated
by the nano-flow raw header (bytes 0–2 MiB) and by PROXI `InstrumentList` (MS:1003028).

**Known gaps.** The six micro-flow raw headers and the subproject XML could not be fetched:
`download.iprox.cn` accepted a single connection during this run (the deposited
`combined_protein.tsv` arrived truncated and every later Range request timed out). The
micro-flow arm's search settings are therefore inferred from the same paper paragraph, and its
NCE (28 %) rests on the paper only. Full detail in `IPX0006638000.evidence.json` (`limitations`).

**Validation.** `parse_sdrf validate-sdrf` (both), `sdrf-tools structure`, `check --offline`,
`check` (online), `convert-openms`, `reconcile`, `schema-check`, `manifest-coverage`, and the repo
CI script all exit 0; `score` 97/100. Commands and output: `IPX0006638000.validation.txt`
(annotation scratchpad).

**Review status.** Both files carry an independent adversarial-review receipt
(`independent-IPX0006638000`, APPROVED). Hashes: main
`5561951f5e82d4f96586dd62caa7234544f6b982e1184dd145f73594cd0732fd` (15 × 38, with
`characteristics[mass]`, `comment[elution conditions]`, `factor value[spiked compound]`,
`factor value[mass]`, and `QY=0 ng` on the pure-HEK293T rows), E. coli arm
`4791ff9917b8751b56609589e6200d6e84b5a7cf93ae5429431fce13607d64d6` (3 × 26).

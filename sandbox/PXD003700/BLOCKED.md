# PXD003700

BLOCKED: mixed SILAC and label-free deposit. The four reviewed SDRFs are held in `sandbox/` because `sdrf-tools rules --record` treats the project-level PRIDE `quantificationMethods = SILAC` as a contradiction of the unlabelled siblings.

- Dataset: https://www.ebi.ac.uk/pride/archive/projects/PXD003700
- Publication: Larsen et al., Sci Signal 2016;9(443):rs9. PMID 27577262, doi:10.1126/scisignal.aaf7329
- Nordic batch: `nordic5_20261225_0006`

## Why this is in sandbox

PRIDE lists Quantification `SILAC`. That flag describes the knockdown / inhibitor arms. The deposit also contains unlabelled MMA-IP runs and one mis-deposited HeLa maintenance run:

| SDRF | rows | files | label |
|---|---|---|---|
| `PXD003700-mma-labelfree.sdrf.tsv` | 55 | 55 | `label free sample` |
| `PXD003700-mma-silac.sdrf.tsv` | 112 | 56 | SILAC light / heavy |
| `PXD003700-proteome-silac.sdrf.tsv` | 56 | 28 | SILAC light / heavy |
| `PXD003700-hela-qc.sdrf.tsv` | 1 | 1 | `label free sample` |

The four siblings cover all 140 deposited RAW files once. Independent review PASS on every file. The two SILAC siblings pass `sdrf-tools rules --record`. The two unlabelled siblings fail that required check solely because the project record says SILAC.

Evidence that those runs are unlabelled:

- Deposited MaxQuant 1.3.0.5 (`MaxQuant_output.zip`) searched only the 28 exp1 MMA files. Every searched row has Multiplicity 1 and empty `Labels0`.
- File names: `ARG_MET_*` MMA runs have no SILAC token; SILAC arms are named `SILAC_*` or `*light-controlheavy*`.
- Spectra of `20150320_QE4_UPLC7_KBS_SCL_SA_ARG_MET_exp2_GndCl_05.raw` show background 8/10 Da precursor pairs and weak heavy Arg10, unlike the SILAC files.
- `20150320_QE4_UPLC7_KBS_SCL_SA_ARG_MET_exp2_GndCl_14.raw` is internally a HeLa maintenance QC run.

Encoding the unlabelled runs as SILAC would make the checker pass and would misstate the deposit. The reviewed SDRF bytes are therefore unchanged.

## What would allow promotion to `datasets/`

A curation-rules path that evaluates labelling per SDRF / per file, or maintainer acceptance of the unlabelled siblings with the MaxQuant and spectra evidence above.

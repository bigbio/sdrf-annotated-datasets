# BLOCKED: IPX0014604000 (PXD072392) — sandbox draft, group labels unmapped

Draft SDRF for the catalase-EV photoaging study. It passes `parse_sdrf validate-sdrf`,
`sdrf-tools structure`, `check --offline`, `score` 95/100 and independent adversarial review, but it
must not be promoted to `datasets/` until the run-to-label map is obtained.

## Why

- The publication (PMID 41859756) and the deposited DIA-NN matrix (`Proteins.tsv`, columns NC1-4,
  UVB1-4, EV1-4) define three groups of four samples.
- The deposit has 12 raw files `BTP-WLL-20250307-03-01..12`, but no deposited record maps run numbers
  to NC/UVB/EV labels (the matrix header carries labels only, no run identifiers).

The SDRF therefore keeps `disease`/`treatment` = `not available` and declares no factor value.

## Verified content

| item | value | source |
|---|---|---|
| organism / strain / sex | Rattus norvegicus, Sprague-Dawley, female | paper + iProX |
| organ | skin (dorsal) | iProX + paper |
| instrument | Q Exactive (MS:1001911) | iProX subproject field |
| acquisition | DIA, DIA-NN library search | iProX protocol |
| cleavage | trypsin (inferred from ≤2 missed cleavages; disclosed) | iProX protocol |
| modifications/tolerances | not available | no search-parameter file |

Note: `convert-openms` fails when the tolerance columns are `not available`; no truthful numeric value
exists in the deposit.

## Unblock

The DIA-NN sample sheet mapping NC1-4/UVB1-4/EV1-4 to the 12 raw files.

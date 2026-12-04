# BLOCKED: IPX0002550000 (PXD029179) — heavy-methyl labels have no verified ontology mapping

No SDRF is provided. The dataset is a methylproteomics method benchmark whose search uses custom, heavy-isotope modification names that cannot be mapped to ontology terms from the deposit.

## What the deposit contains

- Two subprojects: "Before BaSCX enrichment" (6 raw) and "After BaSCX enrichment" (18 raw), HeLa digests.
- Filenames encode digestion (`Trypsin` vs `Trypsin_LysC_ArgC`), an optional carboxylic amidation step (`DEblock`), peptide load (25/50/100/200 ug) and technical replicate (tech1..4, with some numbers missing).
- Per-run MaxQuant parameter XML files are deposited. They set:
  - fixed: `Met4`, `Propionamidation(C)`;
  - variable: `K1_Me`, `K2_Me`, `K3_Me`, `R1_Me`, `R2_Me`, `Acetyl (Protein N-term)`;
  - enzyme `Trypsin/P`, 3 missed cleavages, 20/4.5 ppm.
- Publication: PMID 33896563 (Anal Chim Acta 2021), not open access; it describes the method but does not tabulate the per-run design.

## Why no SDRF

The methyl marks are heavy-isotope labelled (`Met4` heavy methionine; `K1_Me`/`K2_Me`/`K3_Me`, `R1_Me`/`R2_Me` heavy methyl forms). These are MaxQuant-internal names, not ontology accessions, and the deposit gives no isotope composition or UNIMOD/XLMOD mapping. Writing them as custom modification names would leave the actual chemistry unverifiable, and choosing UNIMOD heavy-methyl accessions from the names alone would be a guess. The run-level design (load series, missing tech numbers, DEblock step) is likewise only implicit in filenames and not stated in a sample sheet.

## Unblock

The isotope composition of `Met4` and the `K*_Me`/`R*_Me` labels (or their UNIMOD accessions), plus a sample sheet giving digestion method, load and replicate for each raw file.

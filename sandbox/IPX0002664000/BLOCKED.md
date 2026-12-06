# PXD023154 / IPX0002664000 - BLOCKED

**Project:** Lipidomics data of cured COVID-19 patients.
**Subprojects:** IPX0002664001 (severe/elderly patients vs healthy controls) and IPX0002664002 (mild/young patients vs healthy controls).

## What the deposit contains
- 24 + 28 RAW runs of lipid extracts (`C*_POS/NEG`, `H*_POS/NEG`), plus identification xlsx tables and XML.
- Subproject titles describe lipidomics comparisons of cured COVID-19 patients versus healthy controls, positive and negative ion modes.

## Why no SDRF is proposed
This is a **lipidomics** dataset (lipid extracts, lipid identifications), not a peptide/protein proteomics experiment. The SDRF-Proteomics template and its required columns (`comment[cleavage agent details]`, protein/peptide modification parameters, protein-level factor design) do not apply to lipid features, and an SDRF built here would misrepresent the data as proteomics.

The sample design itself (patient vs control, POS/NEG runs) is visible, but the correct metadata standard for these files is a lipidomics/metabolomics one, not SDRF-Proteomics.

## What would unblock it
A decision to annotate this as lipidomics with the appropriate metabolomics metadata standard (not SDRF-Proteomics), or a proteomics subproject from the same study.

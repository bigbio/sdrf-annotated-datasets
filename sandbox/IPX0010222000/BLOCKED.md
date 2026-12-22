# BLOCKED: IPX0010222000 — species mismatch and mixed acquisition modes

No SDRF is provided. The deposited species annotation contradicts the sample names, and the runs mix neoantigen discovery with PRM validation.

## What the deposit contains

- 6 raw files: `Neo_SH05_C57-Db`, `Neo_SH05_C57-Kb`, `Neo_SH05_C57-Tib26`, `C57_Hep1-6_SN135_MHCI_PRM`, `C57_liver_SN136_MHCI_PRM`, `pepmix_prm_0p005ug` on an Orbitrap Eclipse.
- iProX records the species as *Rattus rattus*, while the file names (`C57`, Hep1-6) indicate mouse C57BL/6 material.
- Discovery runs and PRM validation runs are mixed, with no per-file condition or replicate mapping.

## Why no SDRF

The organism cannot be annotated consistently between the deposit metadata and the files, and the six runs do not form a single acquisition design that can be mapped to samples.

## Unblock

The correct organism and a per-file table giving sample, MHC allele, acquisition mode (DDA/PRM) and group.

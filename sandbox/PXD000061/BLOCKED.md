# PXD000061: BLOCKED (incomplete)

Two of the three experiments are annotated (global profiling, 2 runs; OGA inhibition, 3 runs).
The O-GlcNAc site-identification experiment (4 runs) is not, so the accession stays in `sandbox/`.

Unannotated runs:

- OGlcNAc_sites_raw_OrbiXL_00396_C02_P002814_B00_F02_R1.RAW
- OGlcNAc_sites_raw_OrbiXL_00396_D02_P002815_B00_F02_R1.RAW
- OGlcNAc_sites_raw_OrbiXL_00396_E02_P002816_B00_F02_R1.RAW
- OGlcNAc_sites_raw_Velos_00469_A08_P003386_B00_F02_R1.raw

Why:

- The paper calls the three LTQ Orbitrap XL runs a "triplicate analysis" of HEK293 cells. The sample
  names in their raw headers are "P002813 GlcNAz" (C02, whose file name says P002814), "P002815 Statin1"
  (D02) and "P002816 Statin2" (E02).
- "Statin1/2" suggests GlcNAcstatin G treatment, which neither the paper, the supplement nor the PRIDE
  record states for the site experiment. The treatment of each sample cannot be established.
- It cannot be established whether the three are biological or technical replicates or different
  conditions, and `characteristics[biological replicate]` takes no reserved word.
- The C02 header and file name give different sample identifiers.

What would resolve it: a statement from the submitter or authors giving, for each of the four runs, the
cell treatment and the replicate relationship, and confirming the C02 sample identifier.

Also known for these runs: LTQ Orbitrap XL runs are CID 35% NCE with a 110 min method; the Velos run is
HCD 40% NCE with a 225 min method. The deposited OGlcNAc_sites.mzid gives 5 ppm precursor tolerance,
0.25 Da (XL) and 0.01 Da (Velos) fragment tolerance, and variable Cys->Dha, Dehydrated (S, T),
Oxidation (M) and Carbamidomethyl (C).

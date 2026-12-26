# PXD003159 - BLOCKED

PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD003159
Publication: Schueller et al., Mol Cell 2016;61:305-314, PMID 26799765, doi:10.1016/j.molcel.2015.12.003

## Reason

The sample-to-file map cannot be established for all 254 RAW files without guessing. No sample table,
experimental design or run list is in the deposit or in the publisher supplement.

### What the public record supports (235 runs, by run name, search folder and supplement)

| run names | runs | sample |
|---|---|---|
| M1_1..M1_22_Mut1, Mut_1_24, Mut_1_25 | 24 | Raji cells, Rpb1 CTD variant M1 |
| M2_*_Mut2 | 32 | Raji, variant M2 |
| M3_1..M3_32_Mut3 | 32 | Raji, variant M3 |
| M4_*_Mut4, Mut_4_18..27 | 27 | Raji, variant M4 |
| M5_*_Mut5, Mut_5_20..29 | 29 | Raji, variant M5 |
| Yst_1_*, Yst_2_*, Yst_Mut2_* | 43 | S. cerevisiae, CTD variants Yst1 / Yst2 (TAP-purified Rpb1) |
| M1_K5..K8, M1_FL5..FL8 (each _1.._3) | 24 | variant M1, control / flavopiridol (2 uM, 2.5 h); the supplement states four replicates each |
| M3_K1..K4, M3_FL1..FL4 (each _1.._3) | 24 | variant M3, control / flavopiridol, by analogy with M1 |

### What blocks

1. **19 runs have no documented sample:** WT_1..WT_5 (`WT_n_Yst_Pol_...`), WT_6..WT_17 (`WT_n_Pol_II`),
   WTrec_18, WTrec_19. The paper uses both endogenous wild-type Pol II (WT) and recombinant wild-type CTD
   (WTrec), and no source says which runs are which. WT_1..WT_5 carry "Yst" in their names and were acquired
   in the same acquisition folder as the yeast-variant pilot runs, but the authors' processing folder groups
   all 19 as "WTrec" and the combined export is named `WTrec_Yst_Mmusculus.pep.xml`. Whether they are human
   or yeast is therefore not settled. No .msf is deposited for them and that export holds no identifications.
2. **Run structure inside each variant is undocumented.** Numbered runs mix gel forms (IIO, IIA, low),
   unlabelled runs and later `Mut_n_m` runs spanning 2012-2013. Which preparation, antibody (anti-HA or
   anti-S2P/S5P), gel slice or re-injection each run is, is not given. Fraction, technical-replicate and
   biological-replicate numbers would be invented. The meaning of the `_1.._3` suffix in the flavopiridol
   experiment is not given either, and M3 replicate numbers rest on run names only.
3. **One run has a conflicting condition label.** The header of `M1_K5_1v2.RAW` records the acquisition name
   `M1_FL5_1v2_150303095545.RAW` (flavopiridol), while the deposited file name and search files say control (K5).

### Other header differences (not blocking)

- `M4_1_Mut4_Pol_IIO` and `M4_2_Mut4_Pol_IIA` were acquired as `M4_1_Mut3_Pol_IIO/IIA`; their identified
  peptides match variant M4, not M3.
- `Yst_1_1_high` and `Yst_1_2_low` were acquired as `Yst_1_high` and `Yst_2_low`, so the variant of the latter
  is uncertain.

## What would unblock it

A run table from the authors (corresponding author D. Eick, or submitter at the PRIDE record) giving, per RAW
file: organism and genotype (especially the 19 WT/WTrec runs), culture or preparation, antibody, gel band or
slice, injection/replicate number, and the true condition of `M1_K5_1v2`.

## Draft SDRF

None kept: a draft would need fraction and replicate numbers that no source gives.

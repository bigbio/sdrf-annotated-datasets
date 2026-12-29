# PXD055865 - held after two failed reviews

Sample identity, digestion and glycan terms were checked. The second review, which read the instrument method inside all 48 raw files, found per-run errors:

- `230522_Esophagus_R1/R2/R3_StcETrypPHEA_Fraction1.raw`: ETD and EThcD are "not applicable", but all three methods ran both.
- `220725_Colon1a_R4_StcETrypPHEA_Fraction2.raw`: ETD and EThcD are recorded, but the method is HCD only.
- The three StcETrypsin runs (`220928_Colon1a_R1`, `221031_Esophagus_R1`, `R2`): ETD and EThcD are "not available", but the methods contain both.
- Oxidation (M) is asserted on the 16 StcE-only glycopeptide rows and the 3 StcETrypsin rows without a source; it is supported on the tryptic PHEA rows.

To unblock: correct the dissociation columns from the raw methods, drop the unsupported oxidation, and run a fresh independent review.

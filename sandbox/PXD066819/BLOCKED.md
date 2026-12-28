# PXD066819: BLOCKED (genotype-to-dimethyl-channel map is contradictory)

## Reason
Each of the three runs holds one light/heavy dimethyl pair (Mac-Gata6 WT + KO). Which genotype got which label cannot be settled.

- PRIDE sample processing protocol (the only explicit statement): "light formaldehyde (Wild type control) or heavy formaldehyde (knock-out)".
- Paper Methods (PMC13132365, doi 10.1172/JCI198632) say only "light formaldehyde or heavy formaldehyde".
- The deposited MaxQuant proteinGroups.txt (Search_results.zip) points the other way. Proteins that paper Figure 4A shows as higher in WT are higher in the HEAVY channel. Fn1 H/L (normalized) is 1.75, 2.53 and 2.59 in runs 1-3. C3 is 1.53, 2.21, 2.45. Fgg is 2.19, 2.11, 2.39. Most Figure 4A KO-higher proteins (e.g. Abcf3, Ezh1, Cox18, Rrp8, Vmn1r101, Reps2) have more intensity in the LIGHT channel.

So either the PRIDE protocol has the labels swapped (heavy = WT), or the paper's group assignment is swapped (light = WT, and Fn1 is higher in KO, against the paper's conclusion). The consistent direction in all three runs argues against a per-run label swap. Choosing either mapping risks inverting the only factor of the study.

Label chemistry is not in doubt: mqpar.xml lists DimethLys0/Nter0 and a custom lab "DimethLys6/Nter6"; precursor masses in msms.txt give +28.0313 (light) and +34.0631 (heavy, UNIMOD:510) per labelled site.

## What would unblock it
A statement from the submitters (Dufour lab, University of Calgary) of which genotype was labelled light and which heavy, or a deposited MSstats annotation file / sample sheet giving it.

## Partial files (not for contribution)
- PXD066819.draft-pride-mapping.sdrf.tsv: 6 rows x 37 columns, follows the PRIDE statement (light = WT). If the answer is heavy = WT, swap the two label values.
  - parse_sdrf (ms-proteomics, vertebrates; cached ontologies): passes with warnings only. sdrf-tools rules: no finding.
  - sdrf-tools build does not accept dimethyl channel names, so it was built with SILAC light/heavy placeholders and a script then replaced them with DIMETHYL0 / DIMETHYL6. Rebuild or recheck this before any use.
  - No evidence manifest, provenance record, schema-check, manifest-coverage or review was done.

## Other points to carry into a final annotation
- Search software: mqpar.xml / parameters.txt give MaxQuant 1.6.0.1 and a 2022 mouse FASTA; PRIDE and paper say MaxQuant 2.4.9.0 and a UniProt FASTA of 11 Aug 2017.
- Raw file names are spelled "Lilian" in the deposit and "Lilan" in mqpar.xml (same S14270-S14272 numbers).
- Biological replicates 1-3 per genotype rest on the three WT and three KO columns of Figure 4A plus the paper's statement that data points generally are biological replicates; no per-mouse table exists.
- Sex, age and developmental stage per mouse are not reported for these samples (the study used both sexes). The C57BL/6J strain value is the stated background of all mice.
- Precursor tolerance 4.5 ppm (main search) and fragment tolerance 0.5 Da (ion trap) come from mqpar.xml.

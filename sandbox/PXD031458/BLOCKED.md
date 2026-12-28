# PXD031458 blocked

Reason: no-sample-map. No public source read says which of the 130 runs (HY_POTS_Plasma_01 to _130) are postural orthostatic tachycardia syndrome (POTS) patients and which are healthy controls, so the study variable cannot be assigned to any run.

Unblock: The submitter or authors supply a table from plasma run number (or mzML file name) to group (POTS or control), ideally with age and sex, and, if the protein table identifiers are used, the run number for each identifier.

## Established

- Human blood plasma; case-control study of 65 POTS patients and 65 healthy controls (paper, doi:10.1038/s41598-022-24729-x, PMID 36414707).
- 130 mzML runs, numbered 01 to 130 (127 dated 2021-06-28; numbers 04, 16 and 38 dated 2021-07-05). One run per number.
- Instrument timsTOF Pro with Evosep One, diaPASEF, 60 samples per day; label free.
- Reduction with dithiothreitol, alkylation with iodoacetamide, Lys-C then trypsin digestion, iRT peptides spiked (supplement).
- Search settings stored in the deposited Spectronaut experiment file: Spectronaut 15; Carbamidomethyl (C) fixed; Acetyl (Protein N-term) and Oxidation (M) variable.

## Why the map is missing

- The supplement states that the biobank randomized the samples and that the mass spectrometry facility did not know which patients belonged to which group.
- The paper and its supplement (MOESM1) give group totals only, with no per-sample table.
- The deposited protein group table has 130 columns headed by numeric identifiers (one with a letter suffix), not by run names, and no group labels. 65 identifiers are 10000 or higher and 65 are lower; no source says what the two ranges mean or how identifiers relate to run numbers.
- File names carry a running number, plate position and acquisition index only.
- The deposited .sne experiment file (6.4 GB) was read only in parts (about the first 30 MB, a section further in, and the end). No group labels were seen in the parts searched.

## Other note

- The PRIDE sample processing text gives 51.4% and 48.6% women; the paper gives 84.6% (POTS) and 80.0% (controls).

## Sources tried

PRIDE project record and file list; Europe PMC full text; article supplement (PMC open-access copy); deposited protein group table; parts of the deposited .sne file. The Europe PMC supplementaryFiles request did not return a usable archive.

# PXD015823: BLOCKED

No SDRF, evidence manifest or provenance record was produced.

Dataset: ATXN2 knockdown in the MEG-01 megakaryoblast cell line, label-free, Orbitrap Fusion.
Public record: PXD015823; PMID 32024018; doi:10.3390/ijms21030967; GEO GSE131308.

## Reasons

1. **12 of the 28 raw files are undocumented (D2_93_1-3, D2_95_1-3, D2_C_1-3, D2_NT_1-3).**
   The PRIDE protocol, the paper (Methods, Results, figure 3), supplementary tables S1-S5, the GEO
   series and the deposited MaxQuant search describe only the 16-day samples. The search summary
   lists the 16 D16 runs and no D2 run. "D2" is not defined anywhere: day 2 after transduction is a
   plausible reading but it is a reading of the file name, and neither the time point nor the cell
   material (MEG-01, or the CD34+ cultures also used in the paper) is stated. The raw headers of
   D2_C_1 and D16_C_1 show the same instrument method and acquisition folder, with no sample
   description.
2. **The replicate type of the 16-day runs is not stated.** There are four MS runs per arm
   (supplementary table S3 and the analysis use them as four columns per group), but the paper never
   calls them biological or technical replicates. It gives n = 3 per condition for the parallel
   RNA-seq and "n = 3" in the figure 3 legend, which covers both the RNA and protein panels. The four
   runs therefore cannot be assigned to four biological samples or to repeated injections.

## What would unblock it

A statement from the submitters or authors of:
- what the D2 samples are (cell material, time point, transduction and selection), and
- whether _1 to _4 (D16) and _1 to _3 (D2) are independent transductions/cultures, separate
  preparations of one culture, or re-injections.

## Established facts (reusable)

- Mapping of the 16 D16 files to study groups is confirmed: log2 of the deposited MaxQuant LFQ
  intensities reproduces the matching column of supplementary table S3 (sh93, sh95, sh002 = "C",
  NT) for at least 99.8% of shared values. See partial_run_table.tsv.
- MaxQuant 1.5.3.30: Trypsin/P, 2 missed cleavages; fixed Carbamidomethyl (C); variable Oxidation (M)
  and Acetyl (Protein N-term); FTMS MS/MS 20 ppm, ITMS 0.5 Da; match between runs; label-free.
  These apply to the D16 runs only, the only ones searched.
- Raw method (D2_C_1 and D16_C_1 headers): Orbitrap Fusion, 162 min, MS1 Orbitrap 120K, DDA with
  3 s cycle, HCD 30%, ion trap MS2, quadrupole isolation 1.6 m/z.
- Sample preparation per PRIDE: FASP.
- Supplement obtained from the PMC open-access data bucket (ijms-21-00967-s001.zip); the Europe PMC
  supplementaryFiles call returned an error on the first tries and the publisher link refused the request.

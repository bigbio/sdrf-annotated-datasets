# PXD029019: held group PRAF2-R5AL6A-TurboID

The SDRF annotates 9 of the 12 deposited raw files. These 3 are held:

| file | vial (SampleInfo.xml) |
|---|---|
| 210730_AlHI_nE_TurboID_Praf_TurboID-Praf2-R5AL6A-n1_1626.d.zip | Slot2:78 |
| 210730_AlHI_nE_TurboID_Praf_TurboID-Praf2-R5AL6A-n2_1627.d.zip | Slot2:79 |
| 210730_AlHI_nE_TurboID_Praf_TurboID-Praf2-R5AL6A-n3_1628.d.zip | Slot2:80 |

## Reason

No source establishes that n1-n3 are three independent immunoprecipitations of this construct. Three source
names with biological replicates 1-3 would assert that, and technical replicates of one preparation would be
equally unsupported.

## What is known

- Construct identity: taken from the run names (TurboID-Praf2-R5AL6A). Reading it as PRAF2 Arg5Ala/Leu6Ala is
  an inference: PRAF2 (O60831) has Arg5 and Leu6, and in the deposited evidence.txt the wild-type peptide
  SEVRLPPLR is found in the three TurboID-Praf2 runs and in none of the R5AL6A runs. No text source defines
  the construct or states its tag.
- The three runs have separate vials and injections, are separate MaxQuant experiments, and are t-tested as
  one three-member group in the deposited workbook (MS digest 2.xlsm). This shows three measurements only.
- They were acquired in the same batch as the annotated runs (2021-08-01).
- The paper states independent immunoprecipitation replicates for PRAF2-V5-TurboID, C1-TurboID-V5 and
  untagged PRAF2 only.

## Checked

PRIDE record and file list; the HAL author copy of DOI 10.1007/s00018-022-04554-1 with supplementary figures
and tables; the deposited MaxQuant folder; SampleInfo.xml of all 12 runs. PMC11802960 is the PMC copy of the
same article (PMID 36167862): its XML holds front matter only, Europe PMC full-text XML answered 500, the PMC
page a captcha and the Europe PMC PDF link 403, so that copy was not read.

Also note: the archive TurboID-C-ERM-n1_1614.d.zip holds a nested copy of the R5AL6A-n3_1628.d folder.

## What would unblock it

A statement from the authors, or a public source, giving how many independent transfections and
immunoprecipitations n1-n3 represent, and what the R5AL6A construct is (mutations and tags).

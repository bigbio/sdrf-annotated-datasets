# PXD063173 / IPX0011739000 - BLOCKED

**Project:** The proteomics data for "Increased matrix stiffness promotes fibrogenesis of hepatic stellate cells through AP-1-induced chromatin priming" (PMID 40506500, doi:10.1038/s42003-025-08160-2).
**Subproject IPX0011739002:** "The core ECM proteins that expressed in cells" - human LX-2 hepatic stellate cell secretome/ECM proteome on 2 kPa vs 40 kPa matrices, Orbitrap Astral, six RAW entries.

## What the deposit contains
- `RAW_20240669-2K_1.zip`, `RAW_20240669-2K_2.zip`, `RAW_20240669-40K_1.zip`, `RAW_20240669-40K_2.zip` - four runs searched together in `20241216_155522_20240669_Report.tsv`.
- `20240633_2K.zip`, `20240633_40K.zip` - two runs searched together in `20241202_090552_20240633_Report.tsv`.
- Spectronaut libraries `.sne` and Report.tsv files; instrument MS:1003378 Orbitrap Astral; label free; trypsin; iodoacetamide alkylation.
- The paper states the secretory/ECM proteomics was performed "over periods of 2 and 4 days" (Fig. 1g = 2 days, Fig. 1h = 4 days).

## Why no SDRF is proposed
The six runs fall into exactly two separately searched batches (four runs in 20240669, one run per stiffness in 20240633), but **no deposited field, PROXI record, supplementary table, or paper sentence maps either batch to the 2-day or 4-day arm**. The resulting design has two possible readings - three replicates per stiffness, or 2-day n=2 plus 4-day n=1 - and the deposit does not choose between them.

Two independent adversarial reviews rejected the artifact on this point:
1. Assigning the 20240633 pair as biological replicate 3 of the 20240669 groups merges a different experimental condition into the replicate set.
2. Restarting replicate numbering per batch leaves two distinct samples sharing the same (treatment, replicate) identity inside one factor group.

The stiffness comparison itself is well supported; the missing timepoint mapping is what prevents a reviewable SDRF. A draft built during this attempt is included next to this note for transparency, but it is **not** proposed for `datasets/`.

## What would unblock it
A run-to-timepoint table (which of `20240669_*` and `20240633_*` are the 2-day and which the 4-day samples), or the cell-culture/acquisition records that establish the same mapping. With that, the design becomes a 2 x 2 stiffness x timepoint experiment and can be annotated and reviewed normally.

Reason: duplicate. PXD024942 is the search-results side of the same experiment as PXD065495, which is already annotated in bigbio/sdrf-annotated-datasets (datasets/PXD065495/PXD065495.sdrf.tsv, 12 rows, one per raw file). The PXD065495 description states that it contains the raw data files corresponding to PXD024942. PXD024942 deposits 36 files (12 mzid, 12 msf, 12 MGF) and no raw files; its 12 run stems match the 12 raw files of PXD065495 (PRIDE writes two of them with a '-_1_' suffix in PXD024942). The paper cites both accessions for the same label-free data.
Unblock: nothing to add for PXD024942; any correction belongs to the existing PXD065495 SDRF.

Checked
- PRIDE records and full file lists of PXD024942 and PXD065495.
- Publication (PMC12860946): Methods and Data Availability.
- datasets/PXD065495/PXD065495.sdrf.tsv (read only).
- Europe PMC supplementaryFiles returned HTTP 500; not needed for the duplicate finding.

Side observations on the existing PXD065495 SDRF (not reviewed)
- comment[instrument] is Orbitrap Fusion Lumos; the protocol text says Q Exactive Plus, the PXD065495 record field says Q Exactive HF, and the PXD024942 record field says Q Exactive.
- comment[modification parameters] is 'not available'; the PXD024942 search protocol gives variable Carbamidomethyl (C) and Oxidation (M).
- It declares sdrf version v1.1.0.

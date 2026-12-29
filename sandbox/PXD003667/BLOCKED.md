# PXD003667: blocked

Reason: no-sample-map. No source states which sample or culture state a deposited run holds. The 42 SWATH file names (letters A-G, numbers 01-06) carry no state, and the wiff sample name is only '8ul injection'. The supplement (Table S2) labels 42 quantification columns as Planktonic/Sessile 1d/Sessile 15d, replicate A/B, injection 1-7, without file names; the deposited SWATH export labels columns by file name without states. The two join one-to-one only by identical protein peak areas (number 01=Planktonic A, 02=Planktonic B, 03=Sessile 1d A, 04=Sessile 1d B, 05=Sessile 15d A, 06=Sessile 15d B; letter A-G=injection 1-7), which is a reconstruction from result values. For the 18 IDA runs (letters A-C, numbers 01-06) only the file-name pattern exists.

Unblock: the submitter states the sample (culture state, biological replicate) behind each file number for the SWATH and IDA runs. Alternatively, a maintainer ruling that the exact value join below counts as a stated mapping would unblock the 42 SWATH runs only (the IDA runs would still have no source).

## Candidate mapping (not used; for whoever unblocks)

All 1464 protein rows match; each of the 42 columns of supplementary Table S2 equals exactly one column of G_Losensky_20140529_SWATH_ExportAll.xlsx.

| File number (G_Losensky_20140530_SWATH_<letter>_<number>) | Table S2 column |
|---|---|
| 01 | Planktonic_A |
| 02 | Planktonic_B |
| 03 | Sessile 1d_A |
| 04 | Sessile 1d_B |
| 05 | Sessile 15d_A |
| 06 (G uses 06b) | Sessile 15d_B |

Letters A to G are injections 1 to 7. The R script in supplementary Table S5 assigns the same order to sample numbers 1-6.

## Public sources checked

- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD003667 and /files/all
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2016/09/PXD003667/ (DDA summary, SWATH export, wiff headers of SWATH_A_01 to 06 and IDA_A_01)
- https://pure.mpg.de/rest/items/item_2346173_7/component/file_2424326/content (public supplement of doi:10.1002/pmic.201600111; the article PDF there is restricted and was not accessed)
- Europe PMC record PMID 27604596 (closed access, no supplement)
- https://d-nb.info/1111904553/04 (thesis table of contents; full text /34 refused with HTTP 403)

The mgf and ProteinPilot group files were not opened. No SDRF was written.

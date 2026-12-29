# PXD045926 — sample count and acquisition evidence needed

The accession-bound [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD045926) reports saliva from 65 participants: 25 controls, 25 smokeless tobacco users, and 15 oral cancer patients. Its deposited file list contains 69 Bruker `.d.zip` RAW files and `Results.zip` (MaxQuant search results).

The deposited `Results.zip/summary.txt` maps 68 exact RAW file stems to MaxQuant experiments: 26 `Control`, 26 `Test`, and 16 `Test P` IDs. The 69th deposited RAW file, `Control_02-6165.d.zip`, is absent from that search summary; `Control_02-6166.d.zip` maps to `Control 02`. The six `_R`-named files are each mapped to their own experiment ID by the search summary, but the record does not explain whether they replace earlier acquisitions or represent separate samples. The exact searched-file mapping is in `annotations/evidence/PXD045926/maxquant_run_map.tsv`.

The paper and project text describe LC-MS/MS and MaxQuant label-free analysis but do not state a supported DDA/DIA acquisition category. Generic MaxQuant `parameters.txt` output toggles and `LC-MS run type = Standard` do not establish the acquisition method.

Needed to approve an SDRF: the run-to-participant sample key reconciling the 69 deposited RAW files, 68 searched runs, and 65 reported participants; the meaning of `_R`; and the actual acquisition method from instrument metadata or an accession-linked method. No SDRF is approved for this accession.

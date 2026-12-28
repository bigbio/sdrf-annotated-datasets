# PXD053611: BLOCKED

Reason: The deposit is a TMTpro phosphoproteomics experiment (ruxolitinib time course, days 0, 3, 7, 28 and 56, PDX models ALL4364 and JH331), but no source that could be read maps TMT channels to model, timepoint or replicate.

Unblock: The submitter (or a person with access to the article supplement, doi:10.1182/blood.2024026482) provides, for each TMT plex, the channel-to-sample table (PDX model, day, mouse or replicate) and which of the 26 raw files belong to which plex and enrichment.

## Checked

- PRIDE record and protocols: https://www.ebi.ac.uk/pride/archive/projects/PXD053611 . No channel map, no replicate layout, no run-to-plex statement.
- File list: 26 raw, 26 mzXML and 26 pepXML files; no design file or sample sheet.
- pepXML headers (https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/01/PXD053611), for example Tio2_1st_2.1.pepXML: JUMP 2.01 search; trypsin (KR, not before P); static TMTpro (+304.2071453) on K and peptide N-terminus and +57.02146 on C; variable +15.99492 on M and +79.96633 on S, T, Y; database path names a HUMAN FASTA. No sample names in the parts read.
- Europe PMC (PMC11923434, not open access): fullTextXML returned HTTP 500; supplementaryFiles answered that the article is not open access.
- PubMed Central efetch: front matter and abstract only. PMC article page: bot check (not bypassed).
- Publisher (https://ashpublications.org/blood/article/145/11/1195/535232/): HTTP 403 (not bypassed).
- PMC open-access bucket: no objects for PMC11923434. A web search and a Europe PMC author search found no preprint of the study.

## Other notes for a later annotator

- PRIDE gives the organism as Mus musculus. The samples are human leukemia cells grown in mice (PDX) and the search used a human database, so characteristics[organism] is expected to be Homo sapiens.
- File names (Tio2_1st_2 to Tio2_1st_20, Tio2_123_2, Tio2_2nd_2, Tio2_3rd_2, Fe_1st_1_2, Fe_1st_2_2, Fe_phos_1_1st, Fe_phos_1_2nd) do not name a model or timepoint. The protocol mentions TiO2 only, not the Fe runs.

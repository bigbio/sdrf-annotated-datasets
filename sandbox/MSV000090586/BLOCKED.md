# MSV000090586: Microbiota-dependent histone butyrylation in the mammalian intestine

Reason: Four deposited method-development/scouting pools (LG_acyl_mix, LG_BAC_pool, LG_BAC_pool02, pool01; 24 of 105 unique raw files, data rows 65-88) have genuinely unknown constituent species and anatomical/synthetic origin across all public primary sources. Under ms-proteomics@2.0.0 (TERMS.tsv), characteristics[organism] forbids 'not available' (allow_not_available=false); under README.adoc lines 580-581 and the independent adversarial review (Finding 1), 'not applicable' is reserved strictly for established inapplicability and cannot encode unknown origins; and under bigbio/sdrf-annotated-datasets's curation gate (sdrf-tools rules / tools/organism_part.py), encoding unknown anatomy honestly as 'not available' is a hard BLOCKER (exit 1) that requires depositor confirmation or manual curation (sandbox/). All other review findings (Finding 2: MT=Variable restricted strictly to the 4 Skyline-mapped runs in analysis_commonLG231_v03.sky; Finding 3: LG_acyl_mix_method09_z23mix_tMS2.raw collision energy confirmed as 30 NCE across all 1,306/1,306 triggered positive dd-MS2 TrailerExtra scan records) have been repaired in the draft SDRF (sha256 4f2ecb55c448826be9026b67e74548fddfd608d738602b4ce4ae4a877d9e7965, candidate for sandbox/ pending depositor confirmation from Peder Lund / Leah Gates or an SDRF-Proteomics standards resolution).

Unblock: Depositor confirmation supplying the missing channel/sample mapping or metadata correction.

## Checked

- `https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000090586` (repository)
- `https://datasetcache.gnps2.org/datasette/database/filename?dataset__exact=MSV000090586` (repository)
- `https://doi.org/10.1038/s42255-024-00992-2` (publication)
- `https://pmc.ncbi.nlm.nih.gov/articles/PMC11520355/` (publication)
- `https://doi.org/10.6084/m9.figshare.24749973` (supplementary)
- `ftp://massive-ftp.ucsd.edu/v05/MSV000090586/methods/Methods/Methods_MassIVE_v01.docx` (repository)
- `ftp://massive-ftp.ucsd.edu/v05/MSV000090586/other/SupplementaryFiles/Skyline/analysis_commonLG231_v03.sky` (search-output)
- `ftp://massive-ftp.ucsd.edu/v05/MSV000090586/raw/RawFiles/` (raw-file)
- `https://www.ebi.ac.uk/ols4/ontologies/ms` (ontology)
- `https://www.ebi.ac.uk/ols4/ontologies/pride` (ontology)
- `https://www.ebi.ac.uk/ols4/ontologies/efo` (ontology)
- `https://www.unimod.org/` (ontology)
- `https://github.com/bigbio/proteomics-sample-metadata` (specification)

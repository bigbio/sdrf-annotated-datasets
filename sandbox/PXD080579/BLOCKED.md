# PXD080579 — BLOCKED

`PXD080579` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD080579)) is held in `sandbox/PXD080579/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Cannot satisfy both ms-proteomics@2.0.0 schema validation and zero-fabrication evidence standards for comment[cleavage agent details] across data rows 10-41 (30 excluded mucus runs and 2 media runs: PS18498_Colon_IF21_inj01.raw through PS18498_Fuji.raw). Nature Methods (doi:10.1038/s41586-026-11292-y, pp. 15-16) documents PreOmics iST kit (Trypsin/Lys-C mix) preparation only for the 9 published engineered colonic intestine luminal mucus runs (rows 1-9: Don47, Don645, IF17). MassIVE README.txt states that the remaining 30 mucus runs are either native tissue mucus or non-protocol organoid tests (not specified per run) and ProteomeDiscovererOutput_20241008_PS18498_reprocessed.xlsx labels F40/F41 as 'media', with no preparation or digestion protocol documented anywhere in the manuscript, preprint, supplements, deposited MassIVE files, R scripts, linked repositories, or .raw file headers. Under ms-proteomics@2.0.0, comment[cleavage agent details] is a required column with allow_not_available=false (rejecting 'not available' in parse_sdrf validate-sdrf), while 'not applicable' would falsely assert no digestion on bottom-up peptide runs that yielded 2,599-5,350 human proteins per file in the Proteome Discoverer search, and extending Trypsin/Lys-C from rows 1-9 to rows 10-41 failed independent adversarial review (important / unsupported-value). Dropping the 32 excluded raw files is also disallowed because all 41 files are co-searched in the deposited Proteome Discoverer output and required to reproduce published abundance values. Depositor confirmation (ruben.lopez_sandoval@roche.com) is required to confirm the digestion reagent/kit used for rows 10-41 (as well as excluded-run sample origin/replicate independence and the OE_14/OE_15 donor-region crosswalk).

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD080579&outputMode=XML
- https://massive.ucsd.edu/ProteoSAFe/proxi/v0.1/datasets/MSV000102372
- https://massive.ucsd.edu/ProteoSAFe/status_json.jsp?task=afde2867bbb14585a24658b2f920cc07
- https://datasetcache.gnps2.org/datasette/database/filename.json?dataset__exact=MSV000102372&_shape=array&_size=1000
- f.MSV000102372/ccms_parameters/params.xml
- f.MSV000102372/methods/README.txt
- f.MSV000102372/methods/ProteomeDiscovererOutput_20241008_PS18498_reprocessed.xlsx
- f.MSV000102372/methods/PS18498_Protein_ibaq_rIBAQ.xlsx
- f.MSV000102372/methods/Supplementary_Table_5_Protein_ranks.xlsx
- f.MSV000102372/methods/Scripts/20241118_PS18498_iBAQre-calcualtion.R
- f.MSV000102372/methods/Scripts/PS18498_1st_proteomics_Ranks.Rmd
- ftp://massive-ftp.ucsd.edu/v13/MSV000102372/raw/ (first 256 KiB headers of all 41 .raw files)
- https://doi.org/10.1038/s41586-026-11292-y (Nature full text PDF and Reporting Summary; PMID:43052451)
- https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-026-11292-y/MediaObjects/41586_2026_11292_MOESM3_ESM.xlsx (HTTP 503 Varnish error on repeated retries)
- https://doi.org/10.1101/2025.05.02.651468 (bioRxiv v1 full text PDF)
- https://www.biorxiv.org/content/biorxiv/early/2025/05/07/2025.05.02.651468/DC1/embed/media-1.xlsx (all 6 sheets including Commercial Kits, Cell Culture Media, Biological Material)
- https://github.com/devsystemslab/Host-microbe_interaction_model (file tree and README.md)
- https://doi.org/10.17632/3jpvw4t4gr (Mendeley Data metadata)
- https://www.ebi.ac.uk/biostudies/files/E-MTAB-16821/E-MTAB-16821.sdrf.txt
- https://cdn.prod.website-files.com/6322f21c2bfa08926805e0fe/6937d43a1f37ee51314b5b71_20250903_iST_8rxn_v6.pdf
- https://cdn.prod.website-files.com/6322f21c2bfa08926805e0fe/6937d74ac72211c5886595d3_20250923_iST_Protocol_method_96rxn_v8.pdf
- https://www.ebi.ac.uk/ols4 (PSI-MS cleavage agent name MS:1001045 children)

## Files

- `sandbox/PXD080579/BLOCKED.md` — this note
- `sandbox/PXD080579/PXD080579.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD080579/PXD080579.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD080579/PXD080579.sdrf.tsv` — local draft artifact, preserved for reference only

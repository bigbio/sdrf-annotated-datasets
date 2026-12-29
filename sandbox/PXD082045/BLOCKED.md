# PXD082045 — BLOCKED

`PXD082045` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD082045)) is held in `sandbox/PXD082045/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

The public record does not say what biological sample each of the 15 runs (S1-1 to S5-3) comes from. (1) The iProX description says five commercial Chouguiyu samples from different enterprises were 'collected and pooled for metaproteomic analysis'. The same submitter's paired metagenome (PRJNA1503667 / SAMN62025285) is a single pool of 0.2 g from each of five commercial samples. (2) The deposited DIA-NN protein matrix shows five prefix-associated groups, which suggests that S1 to S5 are not 15 equivalent aliquots of one pool, but no record says that S1 to S5 are the five manufacturers' samples. (3) No record says whether the suffixes -1 to -3 are different fish or packages (biological replicates), separate preparations of one homogenate, or repeat analyses. Any choice of source name, biological replicate and technical replicate would be a guess about biological sample size (SDRF v2.0.0 section 9.2). No SDRF was built.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD082045 (publication pending; description and file list)
- https://www.iprox.cn/page/project.html?id=IPX0018709000 (project and subproject records: summary, experiment protocol, informatics protocol, species, tissue, instrument)
- http://download.iprox.org/IPX0018709000/IPX0018709001/report.pg_matrix.tsv (downloaded and analysed)
- http://download.iprox.org/IPX0018709000/IPX0018709001/report.pr_matrix.tsv (column header read)
- http://download.iprox.org/IPX0018709000/IPX0018709001/proteins.tsv (first 200 kB only; a transition list with per-run file names in the part read)
- http://download.iprox.org/IPX0018709000/IPX0018709001/proteins.fasta (first 100 kB only; gene_N contig-derived entries)
- First 2 MB of each of the 15 raw files at http://download.iprox.org/IPX0018709000/IPX0018709001/
- https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1503667
- https://www.ncbi.nlm.nih.gov/biosample/SAMN62025285
- https://www.ncbi.nlm.nih.gov/sra/SRX34571507
- Europe PMC, OpenAlex, Crossref and web searches for an origin publication: none found for this dataset
- https://doi.org/10.1016/j.foodres.2026.119805 (related peptidomics paper by the same group; abstract only, no open-access copy, publisher page returned HTTP 403; not confirmed to use these samples)

## Files

- `sandbox/PXD082045/BLOCKED.md` — this note
- No SDRF was built (see reason above).

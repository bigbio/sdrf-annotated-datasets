# MSV000088421: Proteomic response of Turicibacter bilis MMM721 to chicken bile and its bile acids

Reason: The run-to-treatment sample map assigning the 12 numbered Turicibacter bilis MMM721 biological samples (Turicibacter_01 through Turicibacter_12; 24 raw files across 2 LC-MS/MS technical replicate injections per sample) to the four published experimental conditions (BHIGL control, BHIGL + 0.1% whole chicken bile, BHIGL + 0.1% TCDCA, BHIGL + 0.1% TCA; n=3 biological replicates per condition) is missing from all public sources. The submitter intended to deposit the key as metadata/MMM_turicibacter_proteomics_sample_key.xlsx, but accidentally uploaded a 4,096-byte macOS AppleDouble resource-fork file (metadata/._MMM_turicibacter_proteomics_sample_key.xlsx; magic bytes 00 05 16 07 'Mac OS X', containing only com.apple.lastuseddate#PS and zero Excel spreadsheet data). Likewise, sequence/._MMM721_prokka_CDS.ffn is a 4,096-byte macOS AppleDouble file. No search outputs (mqpar.xml, summary.txt, proteinGroups.txt, experimentalDesignTemplate.txt), MassIVE reanalyses, MassIVE comments, linked code/data repositories, or supplementary sample tables exist, and direct binary header inspection of all 24 deposited .raw.zip files confirms that none encode treatment labels (only numbered filenames 200319/200325/200328_Turicibacter_01..12.raw and autosampler vial positions BC1-BC8 and BD1-BD4). Assigning conditions without depositor confirmation would fabricate the experimental factor.

Unblock: Depositor (Joel Maki / Torey Looft) must upload the real MMM_turicibacter_proteomics_sample_key.xlsx (or provide the mapping of Turicibacter_01..Turicibacter_12 to BHIGL, BHIGL + Bile, BHIGL + TCDCA, and BHIGL + TCA, plus MaxQuant search parameters/modifications).

## Checked

- `https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000088421` (repository)
- `https://massive.ucsd.edu/ProteoSAFe/QueryMSV?id=MSV000088421` (repository)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088421/` (repository)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088421/ccms_parameters/params.xml` (search-output)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088421/metadata/._MMM_turicibacter_proteomics_sample_key.xlsx` (supplementary)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088421/sequence/._MMM721_prokka_CDS.ffn` (repository)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088421/raw/` (raw-file)
- `https://massive.ucsd.edu/ProteoSAFe/MassiveServlet?function=reanalysis&task=f9285df068a64a82a5bf3b0e2cb5c529` (repository)
- `https://massive.ucsd.edu/ProteoSAFe/MassiveServlet?function=comment&task=f9285df068a64a82a5bf3b0e2cb5c529` (repository)
- `https://pmc.ncbi.nlm.nih.gov/articles/PMC9250206/` (publication)
- `https://www.ebi.ac.uk/biostudies/api/v1/studies/S-EPMC9250206` (publication)
- `https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD017837` (repository)
- `Web searches for Joel Maki PhD dissertation (Iowa State University), GitHub, Zenodo, Figshare, OSF, and MassIVE datasets` (code-repository)

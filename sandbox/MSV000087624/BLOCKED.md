# MSV000087624: Commensal Clostridiales strains mediate effective anti-cancer immune response against solid tumors

Reason: No SDRF-Proteomics file can be built. (1) The deposit holds 0 vendor raw acquisition files: the 248 listed files are 240 converted mzML peak lists (120 submitted under peak/, 120 under ccms_peak/), 4 mzTab, 2 sample-metadata spreadsheets, 1 params.xml and 1 statistics.tsv, and the MassIVE page reports dataset_has_raw = false. SDRF comment[data file] must name vendor raw files, not mzML. (2) The data appear to be mouse serum metabolomics, not proteomics: the origin paper's data listing, as returned by a web search (full text not read), gives MSV000087624 as the mouse serum metabolomics dataset; the MassIVE record lists an Agilent 6550 Q-TOF and 'No PTMs are included in the dataset'; the cohort 1 injection sheet records PBS / Butyrate / But-prod perturbations and names no digestion or proteins.

Unblock: Nothing for reason (2): a metabolomics dataset is out of scope for SDRF-Proteomics. If the mzTab or an mzML showed peptide-level proteomics, vendor raw files (Agilent .d) would still have to be deposited.

## Checked

- `https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000087624` (repository)
- `https://massive.ucsd.edu/ProteoSAFe/proxi/v0.1/datasets/MSV000087624` (repository)
- `https://massive.ucsd.edu/ProteoSAFe/QueryMSV?id=MSV000087624` (repository)
- `https://datasetcache.gnps2.org (file listing for MSV000087624)` (repository)
- `MassIVE ccms_parameters/params.xml` (repository)
- `MassIVE metadata/scharl1 samples metadata.xlsx` (repository)
- `PubMed/Europe PMC record 34453895` (publication)
- `web search for MSV000087624` (repository)
- `https://github.com/zellerlab/commensal_clostridiales` (code-repository)
- `sdrf-probe lit search MSV000087624; PRIDE-style prefetch` (search-output)

# MSV000088180: Biomarker candidates for tumours identified from deep-profiled plasma stem predominantly from the low abundant area

Reason: Mandatory column comment[cleavage agent details] (ms-proteomics@2.0.0: required, allow_not_available=false, allow_not_applicable=true) cannot be populated without fabrication for 275 of 313 DIA acquisitions (229 P705 pan-cancer cohort/QC-pool/QC-new, 38 CQE MARS14 depleted FASP, and 8 P807 gradient-ramp). Exhaustive inspection of all public sources establishes physical trypsin (2 ug sequencing-grade trypsin, Promega) ONLY for the 38 CQE neat plasma runs (SExp4-native). For the remaining 275 runs, PAC (citing Batth et al. 2019) and FASP (citing Wisniewski et al. 2009) name preparation approaches without stating the physical protease(s) (e.g., Trypsin alone vs Lys-C + Trypsin), and QC-new / gradient-ramp sample prep are undescribed. Deposited Spectronaut/SpectroMine .sne and .kit files specify Trypsin/P as the in silico search/protein-inference rule (recorded in comment[search cleavage rule]), which cannot establish physical digestion enzyme(s). Setting comment[cleavage agent details] to 'not available' on those 275 rows (and retaining NT=Trypsin;AC=MS:1001251 on the 38 CQE neat rows) causes parse_sdrf validate-sdrf and sdrf-tools structure to fail on allow_not_available=false; 'not applicable' is factually false for enzymatically digested peptides; and assigning physical Trypsin without preparation-specific evidence was rejected twice in independent adversarial review (entries 1 and 3, instructing escalation of the mandatory field if the enzyme cannot be established). Escalated as a metadata-missing blocker (candidate for sandbox/ pending depositor confirmation of physical digestion enzyme(s)). All other review findings (single source name 'gradient-ramp-depleted-plasma-pool' with technical replicates 1..8 for P807, and withholding Oxidation/Acetyl/Carbamidomethyl on P807 R02) have been fixed in samples.tsv, technical.tsv, and evidence_manifest.json.

Unblock: Depositor confirmation supplying the missing sample/run metadata or valid raw acquisition files.

## Checked

- `https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000088180` (repository)
- `https://massive.ucsd.edu/ProteoSAFe/proxi/v0.1/datasets/MSV000088180` (repository)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088180/peak/` (data-repository)
- `https://europepmc.org/articles/PMC9251764` (publication)
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9251764/supplementaryFiles` (supplementary)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088180/peak/` (raw-file)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088180/other/Five%20cancer%20study%20SN%20Report.xls` (search-output)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088180/other/Five%20cancer%20study%20library.kit` (search-output)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088180/other/Five%20cancer%20study%20SN%20Experiment.sne` (search-output)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088180/other/CQE%20depleted%20plasma%20SN%20Report.xls` (search-output)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088180/other/CQE%20neat%20plasma%20SN_Report.xls` (search-output)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088180/other/CQE%20native%20plasma%20SN%20Experiment.sne` (search-output)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088180/other/CQE%20depleted%20version%20SN%20Experiment.sne` (search-output)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088180/other/Gradient%20ramp%20depleted%20plasma.sne` (search-output)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088180/other/Gradient%20ramp%20depleted%20plasma%20library.sne` (search-output)
- `ftp://massive-ftp.ucsd.edu/v04/MSV000088180/other/CQE%20depleted%20plasma%20ttest.txt` (search-output)
- `https://www.ebi.ac.uk/ols4/` (ontology)
- `https://github.com/bigbio/proteomics-sample-metadata` (specification)

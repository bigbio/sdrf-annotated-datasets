# MSV000089824: Cheese_Rind_Bacteria_Protein_Profiles

Reason: Blocked by three compounding, unresolvable issues that prevent producing a truthful, valid SDRF-Proteomics v2.0.0 file without fabricating metadata: (1) spec-limitation: MSV000089824 is MS1-only linear MALDI-TOF intact protein profiling (IDBac, Bruker microflex LT, positive linear mode, 2000-20000 Da, msLevel=1 only, 0 MS2 scans, no fragmentation, no cleavage, no database search), for which ms-proteomics@2.0.0 has no truthful PRIDE:0000659 acquisition method descendant (all 12 descendants are MS/MS/DIA/PRM/SRM methods; not applicable and not available fail validation with exit code 1); (2) files-missing & multi-replicate bundling: each of the 19 deposited .mzXML files (raw/idbac_online_protein_data/*.mzXML) consolidates 4 unpooled independent biological replicates (scanCount=4 from 4 separate Bruker MALDI target-spot fid files) into a single label-free file, while the 76 individual native Bruker fid raw files are absent from the deposit, so SDRF v2.0.0 cannot encode the 4 biological replicates without either failing duplicate-file checks or fabricating N=1/pooled design; and (3) contradicting-evidence: 3 of the 4 inspected .mzXML files wrap Bruker fid parent directories whose isolate IDs contradict the deposited filenames (BrachybacteriumEP1_1.mzXML wraps EP3_CCA, BrachybacteriumEP6_1.mzXML wraps EP1_CCA, BrachybacteriumEP7_1.mzXML wraps EP33_CCA), and the origin paper (Luu et al. 2023, Analyst, DOI 10.1039/d3an00408b) contradicts itself on strain EP6 (Brevibacterium sp. EP6 in Table S1 and '12 Brevibacterium, 3 Brachybacterium' in Methods vs Brachybacterium sp. EP6 in Figures S9/S10 and MassIVE MSV000089824/MSV000091361), with no public isolate-renaming key anywhere.

Unblock: Depositor confirmation supplying the missing channel/sample mapping or metadata correction.

## Checked

- `https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000089824` (repository)
- `https://massive.ucsd.edu/ProteoSAFe/QueryMSV?id=MSV000089824` (repository)
- `https://massive.ucsd.edu/ProteoSAFe/proxi/v0.1/datasets/MSV000089824` (repository)
- `https://massive.ucsd.edu/ProteoSAFe/QueryMSV?id=MSV000091361` (repository)
- `https://doi.org/10.1039/d3an00408b` (publication)
- `https://pmc.ncbi.nlm.nih.gov/articles/PMC10330857/` (publication)
- `https://doi.org/10.1101/2023.03.13.532449` (publication)
- `https://doi.org/10.1038/s41467-026-75579-4` (publication)
- `https://github.com/gtluu/blanka2` (code-repository)
- `https://www.ebi.ac.uk/ols4/ontologies/pride/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FPRIDE_0000659` (repository)
- `raw/idbac_online_protein_data/BrachybacteriumEP1_1.mzXML` (repository)
- `raw/idbac_online_protein_data/BrachybacteriumEP6_1.mzXML` (repository)
- `raw/idbac_online_protein_data/BrachybacteriumEP7_1.mzXML` (repository)
- `raw/idbac_online_protein_data/BrachybacteriumJB7_1.mzXML` (repository)
- `mzspec:MSV000089824:ccms_peak/idbac_online_protein_data/BrevibacteriumJB5_1.mzML:scan:1` (repository)

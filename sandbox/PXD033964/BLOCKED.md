# PXD033964 annotation blocked

PXD033964 (surface trypsin-shaving proteomics of P. falciparum ring cultures and uninfected erythrocytes, Musasia et al., Nat Commun 2022, doi 10.1038/s41467-022-31640-6, PMC9281573, PMID 35835738) is a label-free DDA study on a Q Exactive HF-X (PX record says Q Exactive HF). The paper cites PXD033964 in its Data Availability statement. 16 deposited `.raw` files (`qecf4-HW0120-01` to `-16`, each with a matching `.mgf`), 0 fractions, one MaxQuant `proteinGroups.txt`, FASTA files and `checksum.txt`.

The run → sample (condition, replicate) map is not available:
- **Paper:** Methods state four conditions (trypsinized ring culture, mock-shaved ring culture, trypsinized uninfected erythrocytes in used media, trypsinized uninfected erythrocytes in fresh media) x four independent biological replicates = 16 samples. No sentence or table says which `qecf4-HW0120-NN` file is which condition or replicate.
- **Deposited `proteinGroups.txt`:** columns are generic `Sample01` to `Sample16` (no experiment names or condition labels). No `mqpar.xml`, `summary.txt`, `parameters.txt` or sample-metadata file is deposited (FTP listing checked).
- **Order inference rejected:** 01-04 / 05-08 / 09-12 / 13-16 = one condition each is plausible but is a guess, so it is not used.
- **Harvard Dataverse (doi:10.7910/DVN/VNIM1A, "Replication Data", linked from the paper's Data Availability):** the file list shows `Figure5.R`, `Figure5.xlsx` and `FMusasia_Readme.txt` as unrestricted, but they could not be read in this environment (the cloud browser only downloads them; the shell has no network). `source data.zip` and the `.pzfx` files are restricted. These may hold the Sample01-16 to condition map.

Search parameters are only partly recoverable (paper: trypsin, in-gel digestion after a short SDS-PAGE run, 120 min gradient, HF-X, 120k MS1, top 25, 27 NCE, human + P. falciparum UniProt proteomes; PX modifications list acetylation and iodoacetamide derivatisation). Mass tolerances and variable/fixed modifications are not stated and no search parameter file is deposited.

Also noted: the PX record's `datasetHistory` lists a different dataset (PXD021560, T. brucei suramin) and should be ignored.

**Evidence checked:** ProteomeXchange PROXI record; PRIDE FTP folder listing and `proteinGroups.txt` header; Europe PMC record; Nature Communications full text (Methods, Results, Data availability); Harvard Dataverse search and file list for VNIM1A.

**To unblock:** the Sample01-16 (or file) to condition and replicate table, e.g. `Figure5.xlsx` / `FMusasia_Readme.txt` from the Dataverse record, or from the authors. With that map this is a straightforward 16-row label-free SDRF (organism mix human erythrocytes plus P. falciparum 3D7/NF54 cultures, to be confirmed from the map).

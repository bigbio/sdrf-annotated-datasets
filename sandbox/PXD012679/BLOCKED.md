Reason: no-channel-map. One iTRAQ 8plex (reporters 113-119, 121 all used in the deposited ProteinPilot result), and no source read says which sample or biological replicate is in which channel.
Unblock: a reporter-to-sample table (genotype/treatment and biological replicate per channel) from the Methods or supplement of doi:10.1002/stem.3249, or from the submitter.

Checked:
- PRIDE record and file list (77 .wiff, 77 .wiff.scan, one ProteinPilot .group, README): wildtype and knockouts are named, channels are not.
- Abstract (Europe PMC): E-cadherin null versus wild type, plus steric inhibition of E-cadherin; no channels.
- D3_160525.group, first and last 20 MB only: search settings and quantitation settings; no sample names on the reporters in the parts read.
- One acquisition file (A09.wiff): sample name "DE E-Cad -1-", no channel information.
- Article full text: publisher returned HTTP 403; Europe PMC has no open full text. Supplement not read. Not retried from another host.
- A related university thesis page: HTTP 403. Not pursued.

Technical facts read from the .group file, for whoever completes the annotation:
- Mus musculus; database Uniprot_Mouse_25May16.fasta; ProteinPilot 4.0.
- Instrument setting "QSTAR Elite ESI" (the .wiff log also says QSTAR Elite).
- Trypsin; iTRAQ 8plex peptide labelled; iodoacetamide; search effort Thorough, ID focus biological modifications (many variable modifications considered by probability).
- MS and MS/MS tolerance values in the file: 0.2 Da.

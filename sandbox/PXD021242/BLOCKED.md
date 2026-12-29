Reason: TMTpro 16-plex with no public channel-to-sample map. The experiment (wp-esf_195) has 24 fraction raw files and, per Table S1 of the paper, 12 degraders in MOLT-4 cells (1 uM, 5 h, 1 replicate each) plus a DMSO control described as biological triplicate, but no source says which reporter channel holds which treatment or DMSO replicate.
Unblock: Submitter provides the TMTpro channel assignment (126 to 134N) for experiment wp-esf_195, including the DMSO replicates and any unused channel.

Checked:
- PRIDE project record and file list (24 .raw, 1 .pep.xml; no design or annotation file).
- Author manuscript text (PMC10294644, via the NCBI BioC service): treatments are referred to Table S1; no channel order.
- Publisher supplementary tables mmc3 (Table S1: identifier, cell type, dose, time, replicates) and mmc5 (strings searched: compound-level experiment identifiers such as wp195.BJG.04.203; no channel labels found). Other supplementary workbooks mmc4, mmc6 and mmc8-mmc12 searched for the experiment identifier; no channel assignment seen.
- Deposited pep.xml header (first 60 kB): TMTpro static modification and quantification method; no channel or sample names.
- Raw file header (first 4 kB of esf2_00340.raw): instrument, plex name and method path only.

Not read: mmc1.pdf (downloaded, not opened) and mmc2 (not retrieved). Europe PMC supplementaryFiles and fullTextXML were refused or failed (article not open access; HTTP 500). The PMC article page returned a reCAPTCHA check and was not pursued. The authors' web tool (proteomics.fischerlab.org) is a JavaScript application and its data were not queried.

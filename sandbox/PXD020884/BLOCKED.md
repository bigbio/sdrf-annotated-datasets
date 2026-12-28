# PXD020884 - BLOCKED (no raw files)

PXD020884 is the targeted (scheduled SRM, QTRAP 5500) validation set of a phosphoproteomic study of ATM, ATR and DNA-PK signalling after neocarzinostatin treatment in human NL-550 (wild-type) and AT59RM (ataxia-telangiectasia) lymphoblastoid cells (Schlam-Babayov et al., EMBO J 2020, PMID 33215756).

Reason: the deposit holds only a Skyline document (.sky), its view file, the chromatogram cache (.skyd) and a README. PRIDE labels the .sky as RAW, but it is not an acquisition file. The document references 76 replicates pointing at SCIEX .wiff files (ARIELB_S171004_*.wiff) that are not deposited, so comment[data file] cannot name a deposited raw file.

Unblock: the submitter deposits the .wiff and .wiff.scan files. The Skyline document carries per-run annotations (Condition, BioReplicate, Time_point, treatment) that would then support the run-to-sample map. Check first: in several NL-550 runs Time_point 0_20 / 0_240 is crossed with Condition 0(240) / 0(20); two replicate entries point at the same file (ARIELB_S171004_041.wiff); the (STD) replicates are reference-standard runs.

Checked: PRIDE project record, file list and FTP directory, README, the Skyline document, the PMC article page (Europe PMC fullTextXML returned HTTP 500), and the file list of the companion accession PXD015455 (98 .raw and 1 .zip; none of these .wiff names). The contents of that zip and the article supplements were not opened.

https://www.ebi.ac.uk/pride/archive/projects/PXD020884

# PXD070866: blocked

Reason: files-missing and duplicate. The deposit is a reanalysis (Prosit-PTM rescoring of MSFragger searches of public HLA data) with no mass-spectrometry data files; its only RAW entry, Fake_Raw_File.raw, is a 10-byte placeholder reading NO_CONTENT.

Unblock: nothing for this accession unless the submitter deposits the searched runs. The samples belong in the source datasets' SDRFs; PXD000394, PXD003790, PXD004894, PXD006939 and PXD009738 are already in datasets/.

Checked:
- PRIDE project record (submission type PARTIAL; organism Homo sapiens; reanalysis stated in the protocols).
- Complete file list (files/all, 8 files): 1 placeholder RAW, 1 FASTA, 6 zips of search and rescoring output.
- Central directory of all six zips (evidence/zip-listings.tsv), and a few small members (parameters, workflow, rescoring logs).
- Europe PMC abstract of DOI 10.1038/s41592-026-03392-4.

Open points:
- The source accession of the Mono_Alleles folders was not established.
- datasets/PXD070864 (a related reanalysis deposit) has an SDRF whose single row names a Fake_Raw_File.raw placeholder. That was not followed here, because a placeholder holds no sample; maintainers may want to decide on one rule for both.

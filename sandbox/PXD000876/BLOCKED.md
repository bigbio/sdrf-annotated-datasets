# PXD000876: BLOCKED

Reason: spec-limitation. The only deposited acquisition files are six per-strain archives (163.zip, 163c.zip, 297.zip, 297c4.tar.gz, Pbi.zip, Pbic.zip). Each holds many separate Bruker .d runs, one per gel slice and injection: 163.zip 150, 163c.zip 150, 297.zip 160, Pbi.zip 156, Pbic.zip 152 .d folders (297c4.tar.gz: only the start was read, which shows several). SDRF needs one comment[data file] per MS run with its fraction identifier and technical replicate; the runs are not deposited as files, and a row per archive would have to state a false fraction identifier. SDRF v2.0.0 allows an archive as data file only when it bundles one acquisition.

Unblock: the submitter redeposits one file per MS run (e.g. one .d.zip per run), or the SDRF specification or curators define how to annotate an archive that holds many runs.

## Checked
- PRIDE record and file list: six archives plus Mascot/OMSSA exports, mzTab and MGF files. No per-run acquisition files.
- Zip directories of five archives and the start of 297c4.tar.gz.
- SampleInfo.xml comments in the runs sampled name strain and gel band (163/98, 163/98c, 297n, pbi, pbi c, 297c4), with two runs per band where adjacent runs were read. The sample map is therefore not the obstacle.
- PRIDE protocols: in-gel digestion of 2 mm gel bands, each extract injected in duplicate.
- Paper: abstract only; full text and supplements were not read.

Once unblocked, also confirm from the paper which strains are the disseminating clones, and check Pbic.zip (152 .d folders, 151 Analysis.yep files).

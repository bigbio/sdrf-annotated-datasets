# PXD032262 annotation blocked

PXD032262 (ChipEXO: convalescent human immune plasma-derived exosomes against SARS-CoV-2, Yeditepe University; Q Exactive, Homo sapiens) has no deposited raw data and no linked publication, so no defensible SDRF can be written.

- **Deposit:** the PRIDE FTP folder holds only 4 Proteome Discoverer search files (`CP1.msf`, `CP2.msf`, `Plazma_2.msf`, `sp1.msf`), 4 mzTab files (`Plazma_I_.mzTab`, `plamma_II.mzTab`, `plamma_III.mzTab`, `sp1.mzTab`; the README types them "RAW" but they are result tables), `README.txt` and `checksum.txt`. There are no `.raw`/`.d`/`.wiff` files, so there is no `comment[data file]` to annotate and the Q Exactive model cannot be confirmed from file headers.
- **Publication:** the PX record says "Dataset with its publication pending", so there are no Methods to give the donor/sample design (which exosome preparation is "CP1", "CP2", "Plazma 1-3", "sp1"), digestion, or search settings.
- **Run -> sample key unknown:** the mapping of the four search files / three plasma mzTabs to biological samples (convalescent plasma exosomes vs other) is not stated anywhere checked.

**Evidence checked:** ProteomeCentral PROXI record (full); PRIDE FTP directory listing and `README.txt`. The `.msf` files (SQLite, 16-139 MB) were not opened (no shell network access); they might name the input raw files and sample labels.

**To unblock:** the submitter's raw files or a sample sheet, or the publication Methods; optionally a read of the `.msf` `WorkflowInputFiles`/`Workflows` tables.

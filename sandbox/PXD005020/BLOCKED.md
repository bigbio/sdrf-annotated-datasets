# PXD005020 annotation blocked

PXD005020 (AGS gastric cells infected with H. pylori oipA "on" / "off" clinical strains, plus an oipA deletion mutant per the abstract; Agilent 6520 Q-TOF; submitter A. Al-Maleki, lab head J. Vadivelu, Univ. Malaya) deposits 57 runs as mzXML + MGF pairs (`005_a/b/c` ... `017_a/b/c` = 13 x 3 files, and `576a/b/c`, `581a/b/c`, `586a/b/c`, `587a/b/c`, `588a/b/c`, `589a/b/c` = 6 x 3 files) plus `peptides.pep.xml`. No vendor raw files (.d) are deposited and the PX record has no sample/file mapping.

The run -> sample key is not available:
- **PX record (ProteomeCentral PROXI full):** only title and abstract; no sample or data processing protocol; publication "pending" (no PMID/DOI), so no Methods text to cross-check.
- **FTP folder:** contains only mzXML, MGF and `peptides.pep.xml`; no sample sheet or README. (`peptides.pep.xml` not opened: multi-hundred-MB, load timed out.)
- **Run names** (numeric 005-017 and 576-589, suffix a/b/c) carry no strain/condition token. The a/b/c suffix is probably replicates but that is inference; which numbers are oipA on, oipA off, deletion mutant or uninfected is unknown.
- **Paper:** not located (Europe PMC accession search rate-limited; no article found citing PXD005020).

Also: no vendor raw file exists for `comment[data file]` (peak-list-only deposit).

**To unblock:** the submitters' file -> condition table (which of 005-017 / 576-589 are which strain/time/replicate), plus the Methods (digestion, fractionation, search settings).

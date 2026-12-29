Reason: species of the lysozyme and cytochrome c standards is not stated by any source read (organism does not allow 'not available'); four raw files each hold several conditions; paper and supplement not retrievable.
Unblock: a curator reads PMC6072536 (materials, supplementary figure legends) and decides how to describe the composite runs.

PXD008092 is a remote IR-MALDI top-down method study on peptide and protein standards (Synapt G2-S), 48 raw files.
The deposited file listing maps most raw files to figures, and file names give the analyte and solvent or pH.

- metadata-missing: No source read states the species of the cytochrome c or lysozyme standards (8 files: 20170831_CYTOCHROMEC_PH3/5/7/9, 20170831_LYSOZYME_PH3/5/7/9) or of those two components of the mix in 20170907_LIVER_MIXPROT. characteristics[organism] does not permit 'not available'; the project-level Homo sapiens/Bos taurus list does not assign them.
- spec-limitation: The deposited listing states that 20161031_UBI_2M_20DEG/40DEG/60DEG each hold consecutive acquisitions in three solvents (water, water + 0.1% TFA, water/glycerol), and that 20170907_LIVER_MIXPROT holds three irradiations of the standard mix on a glass slide followed by three on beef liver tissue. One SDRF row per data file cannot separate these samples.
- source-inaccessible: The paper and supplement could not be retrieved. They may also give the concentration behind the suffixes 4-7 of the sensitivity series (20160920_AGI_*, AGI_GLY_*, UBI_*), which the listing ties only to Figures S2-S4.

Sources checked: PRIDE record and file list, deposited listing xlsx and ProteinSequences.txt (angiotensin I and bovine ubiquitin only), 21 raw headers, abstract.
Unavailable: Europe PMC fullTextXML returned HTTP 500 and supplementaryFiles answered 'not open access'; NCBI efetch returned front matter only (publisher disallows XML download); the publisher full-text page returned HTTP 403. The free PMC web page was not fetched after these refusals.

Notes:
- Raw headers were read for only 21 of 48 raw files (slow, repeatedly reset FTP connections); they name SYNAPT G2-S.
- Headers of 20160920_AGI_5, 20160920_AGI_GLY_5 and 20160920_UBI_4 give Acquired Name ..._AGI_4, ..._AGI_GLY_4 and ..._UBI_3, so the numeric file suffix disagrees with the acquisition name.
- The deposited file listing names AGI_2M_*DEG, 2016062x and 20161004/07 files that are not deposited (PARTIAL submission).

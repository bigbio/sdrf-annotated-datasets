
No SDRF built: the run-to-genotype map cannot be established.

- Study: AP-MS, expression proteome and RNA-Seq of HCT116 cells with mutant vs wild-type beta-catenin (PMID 29747501, doi 10.1021/acs.jproteome.8b00180).
- Deposit: 16 raw files (Cyt_{1-4}_{1,2}, Nuc_{1-4}_{1,2}; LTQ Orbitrap Velos per raw headers) and 8 Mascot .dat files (D075/K030 x cyt/nuc x sample1/2).
- What is known: compartment from the file names; PRIDE says each genotype x compartment combination was run twice, 2 gel fractions per lane.
- What is missing: which of the numbers 1-4 is mutant or wild type, and what D075 and K030 are. File numbering is not a source.
- Tried: PRIDE record and file list; Europe PMC (PMC7385754 is an author manuscript, not open access: fullTextXML refused "not open access", supplementaryFiles returned an error); raw headers of all 16 files (sample string is only "Digest of PC 1A Jan 10 2013"); .dat headers (merged mgf labels cyt1..nuc4, no genotype; labels do not map one-to-one to the .dat names).
- Would unblock: the paper's Methods/Supporting Information, or a run list from the authors, giving genotype per Cyt_n/Nuc_n.
- Note for a later annotator: the deposited .dat searches use 1.2 Da / 0.6 Da, no fixed modification; PRIDE text says 15 ppm / 0.8 Da and carbamidomethyl fixed.

Recheck: the full paper (PMC7385754, open-access bucket) was read. It gives the design (Delta45 mutant vs wild type, nuclear and cytosol, each replicated twice) but no file numbering, clone code or D075/K030. Still blocked.

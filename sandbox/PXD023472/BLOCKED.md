# PXD023472 - blocked

Reason: the deposit holds no usable spectra for part of the study and does not say which sample each gel band came from, so data files cannot be assigned to samples.

Publication (found by title search; the PRIDE record lists none): Lanzafame et al., Nucleic Acids Research 49:10911 (2021), doi:10.1093/nar/gkab819, PMID 34581821, PMC8565352.

Facts:

- The paper describes one MS experiment: bands of a silver-stained gel of a tandem affinity purification from CS3BE-wtCSAFlag-HA cells (control CS3BE-cassette1), identified by MALDI-TOF peptide mass fingerprinting (Figure 2A, Appendix Table S8). Table S8 lists proteins only, with no band number, lane or treatment.
- Deposited names carry NT, K, MD or no suffix. The paper uses menadione (MD) and KBrO3 as treatments, but only for immunoblot TAP experiments. It does not say that treated samples were analysed by MS. Reading NT, K and MD as treatments is an inference, and the unsuffixed bands stay unassigned.
- The Mascot PMF results fall into two sets. All 15 searches dated October-November 2012 (unsuffixed names) are reproduced completely by the peak list of the same name. None of the 20 searches dated April-May 2013 (NT, K, MD names) is reproduced by any deposited peak list (best case: 10 of 14 masses within 100 ppm). The spectra searched in 2013 therefore appear to be missing.
- Several peak lists are byte-identical under names that imply different bands or treatments: 12-14NT_CUL4B = 18-21MD_CUL4A; 34_FECH = 34K_COPS2; 7_DDB1 = 7NT_HDAC7; 28_ERCC8 = 28-31K_TUBB4A = 28-31K_TUBB4B; 27_GPS1 = 25-27NT_CCT8 = 25-27NT_IFNK.
- No vendor raw files are deposited (partial submission: peak lists, .dta files and Mascot XML only).
- Seven .dta MS/MS spectra were searched as ESI-TRAP (precursor 1.2 Da, fragment 0.6 Da). Neither the paper nor the record names an ion-trap instrument.
- For a later annotation: the searches used 100 ppm precursor tolerance for PMF, while the paper and record state 50 ppm.

Unblock: the submitter provides (1) the peak lists or raw spectra behind the 2013 searches, (2) a table giving, for every spectrum, the band, the gel lane, the cell line and the treatment, including what NT, K, MD and no suffix mean, and (3) the instrument used for the ESI-TRAP MS/MS spectra.

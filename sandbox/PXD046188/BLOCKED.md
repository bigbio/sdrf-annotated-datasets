# PXD046188 - BLOCKED (reanalysis of eight already annotated studies)

## Established
- PXD046188 is a reanalysis deposit. Its record and publication (PMID 38810119, doi 10.1021/acs.jproteome.4c00187) state that
  public rice phosphoproteomics data from PXD000923, PXD002222, PXD002756, PXD004705, PXD004939, PXD005241, PXD012764 and PXD019291 were searched again.
  No new samples or acquisitions are described.
- All eight source accessions already have an SDRF in this repository (datasets/<accession>/, 70 rows in total; PXD002756 has three runs that are not in this deposit).
- The deposit holds 64 mzML.gz files. Every one matches, by file name (ignoring extensions, spaces and underscores), a data file in those eight SDRFs.
- The three Nip_0h runs appear in both PXD004705 and PXD004939, so per-source counts sum to 67 for 64 files.
- Per source: PXD000923 10, PXD002222 6, PXD002756 5 of 8, PXD004705 9, PXD004939 9, PXD005241 18, PXD012764 6, PXD019291 4.
  The PXD002756 runs not in this deposit are Orbi00315XM (3ug_Recal), Orbi00854XM (T-2) and Orbi00860XM (2ug-3).
- Headers of seven mzML files (LHY_T1, leaf 0h test1, Orbi00308XM, ABA 12h R1, BR 12h R1, callus F3, P17540) name the matching original file as sourceFile. Other headers were not read.

## Data-integrity observation
Two deposited mzML files look truncated: Rice_phos_callus_TiO2_25per_F3_R1.raw.mzML.gz is 2,097,152 bytes and
Rice_phos_mature_panicles_TiO2_25per_F1_R1.raw.mzML.gz is 27,262,976 bytes. The corresponding PXD005241 raw files are about 786 MB and 662 MB.
The files were not downloaded in full to test them.

Reason: duplicate. A PXD046188 SDRF would repeat, run for run, sample annotations that already exist under the eight source accessions.
Unblock: A curator decides that reanalysis deposits get their own SDRF. It can then be built from the eight source SDRFs, with data files renamed
to the deposited mzML names and the reanalysis search settings (paper and PRIDE data protocol), and the two suspect files checked.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD046188
- https://europepmc.org/article/PMC/PMC11232104

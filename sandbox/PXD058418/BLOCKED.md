# PXD058418: blocked

Reason: duplicate - all 30 raw files are already annotated in datasets/PXD069830 (the published deposit of the same laboratory's study).
Unblock: a maintainer decides that PXD058418 should have its own SDRF despite the shared runs; otherwise no new file is needed and the rows in datasets/PXD069830 should be corrected instead.

## Established
- All 30 PXD058418 raw file names (240312_EX1_sloosl_*) occur in datasets/PXD069830/PXD069830.sdrf.tsv and in the PXD069830 file list, with equal sizes.
- Byte-range comparison (first and last 256 KiB) of N_DMSO_1, EGFP_probe_4 and N_NC_lib: identical between the two PRIDE directories. The other 27 files were compared by name and size only.
- PXD069830 is linked to Reber et al., Mol Syst Biol 2026 (PMID 42393339, DOI 10.1038/s44320-026-00229-2). PXD058418 lists no publication.
- A complete run map exists (deposited read_me.xlsm): cell line mTurbo-Nt-CAMKK2 or mTurbo-EGFP; DMSO, SGC-CAMKK2-1N (negative control) or SGC-CAMKK2-1 (probe); replicates 1-4 plus one library run per group (30 runs). The protocol says library runs are pooled condition samples acquired by DDA; the other runs are DIA.

## Problems seen in the existing datasets/PXD069830 rows for these 30 runs
- organism part is "serum"; the samples are HEK293 Flp-In cell lines.
- No cell line, bait or compound treatment is recorded.
- The library runs are marked data-independent acquisition; they are DDA according to both the deposit protocol and the paper.
- Both Fusion Lumos and Exploris 480 are listed on each row; the paper assigns the Lumos to PRKCA single-dose proximity labelling, AP and AP-LiP, and the Exploris 480 to the other proximity labelling samples.
- Biotin (K) and Oxidation (M) variable modifications of the PXD058418 search are absent, and Lys-C is missing from the digest.

## Unresolved conflict
PXD058418 protocol: compounds at 10 uM for 3 h, then biotin for 1 h, 0.1% DMSO. Paper single-dose description: 1 uM for 4 h with biotin in the last hour, 0.01% DMSO. Resolve before adding dose or time values.

## Sources tried
PRIDE record and file list; read_me.xlsm; header rows of the two Spectronaut reports; checksum files and file lists of both PXD058418 and PXD069830; Europe PMC search (no hit for the accession; full-text request and several queries returned server errors); PMC13538393 full text from NCBI. The .sne files, the paper's supplement and its code repository were not read because the duplicate decision does not depend on them.

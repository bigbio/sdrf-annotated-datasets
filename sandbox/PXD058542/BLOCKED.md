# PXD058542 - BLOCKED (no SDRF written)

Dataset: mouse cholangiocarcinoma tumor tissue, diaPASEF on a timsTOF Pro (Bruker .d, 7z-packed), 20 raw files.
Paper: Minini et al., Hepatology 2025, doi:10.1097/hep.0000000000001545 (PMID 41037683).

## Why it is blocked
The sample-to-file map and the experimental design cannot be established from public evidence.
The only sample information is in the file names, e.g. `240313_MiMI_nE_TTP_DIA_Liver_n1-5_prCISOLp_3_11447.d.7z`,
which carry four group codes (`prCISOLp`, `prCPD1Lp`, `prGISOLp`, `prGPD1Lp`) x 5 numbered files.
Reading these as control/GIONF x isotype/anti-PD-1 (and `_1`..`_5` as individual animals, or as injections) would be a guess
from file naming, which the procedure forbids. Nothing in the deposit confirms:
- what each code means (treatment arms, laser/photothermal treatment, antibody),
- whether the five files of a group are different animals or re-injections,
- the tumor model (cell line, strain, implantation site) and the sampled tissue (PRIDE organismParts says only "Cholangiocarcinoma cell line"; the file names say "Liver"),
- sex, age, and any control or non-tumor arm.

## What was tried
- PRIDE project record and full file list (PXD058542): 20 `.d.7z` raw files, DIA-NN output `Results_DIA-NN_PRIDE.7z`, `report.tsv`, FASTA `mSp_240102_17184.fasta` (mouse), `quant_DIANN.7z`. No sample sheet or design file.
- DIA-NN log and `report.pg_matrix.tsv` (read from the deposited archive): the run-to-file order only; column headers are file paths. The search settings are clear (DIA-NN 1.8.1, library-free, trypsin, 1 missed cleavage, Cys carbamidomethyl fixed, Met oxidation and N-terminal acetylation variable, 10 ppm MS1 and MS2) but give no sample information. Marker proteins in the protein group matrix vary a lot between runs (for example keratins and muscle proteins), so the data do not describe tissue identity in a way that could be stated as fact.
- Raw-file header of the first `.d.7z`, read by HTTP range requests: `analysis.tdf` GlobalMetadata (timsTOF Pro, dia-PASEF method "dia-PASEF - short gradient.m", m/z 100-1700, 1/K0 0.85-1.30, DIA windows 475-1000 m/z of 25 Th, acquired 2024-03-13), nanoElute system-info. The SampleName field repeats the file-name code only; `Description` is empty. `SampleInfo.xml` sits behind about 4.6 GB of the solid archive and could not be read by range requests (connection reset by the proxy).
- Europe PMC: abstract only (no open full text). Web search found only the abstract (no methods, no supplement).
- Blocked in this session: doi.org, journals.lww.com, api.crossref.org, api.openalex.org, api.archives-ouvertes.fr, api.cellosaurus.org (network policy); not worked around.

## What would unblock it
Any one of: the paper's Methods/supplement (mouse model, group definitions, n per group), a sample sheet from the submitters
(ideally a file-to-animal and file-to-arm table, plus whether files `_1`..`_5` are biological or technical replicates), or the
`SampleInfo.xml` / Bruker sample table of the raw folders. With that, the dataset is a straightforward label-free diaPASEF
SDRF (ms-proteomics + vertebrates + dia-acquisition, 20 rows).

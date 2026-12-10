# PXD058096 SDRF annotation report

## Study
Comparative Proteomic Analysis of Dental-Origin Stem Cells: Insights into Regenerative Potential (Tez BC et al., Stem Cell Rev Rep 2025;21(7):2287-2297, PMID 40685492, DOI 10.1007/s12015-025-10936-2). Human DPSC, PDLSC and SHED, whole-cell proteome and secretome, SCIEX TripleTOF 5600+, label-free, MaxQuant LFQ. Paper is closed (Springer, not in PMC); only the PRIDE protocols, the file names and the PX record were used. The PX record cites this paper by PMID/DOI, but the full text was not read, so the paper was not checked for the accession.

## Scope, evidence and decisions
Status: sandbox. 50 rows x 34 columns, templates ms-proteomics + human, validated with parse_sdrf (each template, structural only because OLS deps are absent) and sdrf_review.py [OK].

Deposited vs annotated: PRIDE v3 files/all lists, per run, a .wiff, a companion .wiff.scan and (for some) a search output `.group` (ProteinPilot, multi-GB, not read). 50 distinct .wiff raw files, all annotated, one row each (label-free). Whole-cell: 36 (DPSC 12, PDLSC 12, SHED 12). Secretome: 14 (DPSC 4, PDLSC 4, DPSC-from-decayed-teeth 6). The `.group` files for the SHED secretome (SHED-1, SHED-2, 1stRep/2ndRep) have no corresponding deposited .wiff, so nothing is annotated for them (PARTIAL submission). Raw file list saved in scratch/PXD058096/PXD058096.raw_list.txt; the build script is there too. The FTP directory listing timed out; the file list comes from the PX PROXI record and PRIDE v3 files/all.

STATED: organism Homo sapiens; three cell types (DPSC dental pulp, PDLSC periodontal ligament, SHED exfoliated deciduous teeth) and whole-cell vs secretome (file names + abstract); MSC populations validated by immunophenotyping (abstract); instrument "Triple ToF 5600+" (protocol; PX lists TripleTOF 5600, I used 5600+ per protocol and no .wiff header was read); IDA acquisition (mapped to DDA); trypsin/Lys-C; TCEP reduction; CAA alkylation (whole-cell) and IAA (secretome); MaxQuant search with carbamidomethyl fixed, oxidation (M) and protein N-term acetylation variable, 10 ppm main search, 0.5 Da MS/MS.

INFERRED (reason for sandbox, no deposited sample sheet and closed paper):
- File-name code: `DC-<1|2|3>-<n>` = DPSC / PDLSC / SHED, sample index n (1 or 2). The index is used as source name and biological replicate; whether n is a donor, a passage or a culture is unknown.
- `A/B/C` suffix on whole-cell runs = the three SDB-RPS StageTip elutions (protocol says each eluent was dried and run separately); annotated as fraction identifier 1/2/3. Secretome runs have no suffix (fraction 1).
- `2ndRep`/`2ndREP`/`1stRep`: repeat injection (technical replicate 2/1). Whole-cell first runs carry no tag and are technical replicate 1. Re-runs (`ReRun`, 210902) are treated as technical replicate 2 of their sample/fraction.
- `Sec_<type>-n` = secretome of that cell type, sample n. `DPSC_SEC_Decayed_n` = DPSC secretome from decayed (carious) teeth; the paper's role for these samples is unknown.
- CID dissociation (the instrument does only CID) and Trypsin as cleavage agent (MaxQuant setting; Lys-C pre-digest not given its own column).

Left `not available`: disease (no donor health status stated; decayed-tooth secretomes may be carious but this was not stated, so no disease term was asserted), age, sex (donor data not in PRIDE text), fractionation method (SDB-RPS stage-tip elution is not an OLS fractionation term I verified), material type for secretome (conditioned medium; no fixed-vocabulary value fits).

Ontology terms verified live in OLS: UBERON:0008266 periodontal ligament (checked), CL:0000134 mesenchymal stem cell, CL:4030035 dental pulp stem cell (checked), MS:1000932/MS:1002584 TripleTOF (checked). UBERON:0001754 dental pulp was seen in OLS search results (dental pulp is the first hit) but is written as the bare label, as the other terms; UNIMOD/PRIDE/MS accessions for modifications, reagents, Trypsin, CID are reused from earlier validated campaign files and were not re-queried live (OLS cache not available offline).

Factors: factor value[organism part] and factor value[cell type] together distinguish DPSC, PDLSC and SHED (SHED and DPSC share dental pulp; SHED and PDLSC share the generic MSC cell type). This is a compromise because CL has no PDLSC/SHED term that was verified.

## Conflicts
PRIDE instrument TripleTOF 5600 vs protocol 5600+ (protocol used). PRIDE modifications "alkylated residue" only; search settings come from the data-processing protocol (MaxQuant), not from a deposited mqpar.xml (none deposited; the .group files are ProteinPilot outputs).

## Review status
Pending.

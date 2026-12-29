# PXD011724 SDRF annotation report

## Study
KILchip v1.0: a Plasmodium falciparum merozoite protein microarray for malaria vaccine candidate prioritization (Kamuyu et al., Front Immunol 2018, doi 10.3389/fimmu.2018.02866, PMID 30619257, PMC6298441). The PRIDE deposit (KEMRI-Wellcome, Kilifi, Kenya) holds LC-MS/MS runs used to confirm the identity of purified recombinant antigens, not a biological-sample proteomics experiment.

## Scope, evidence and decisions
sandbox: 15 rows x 33 columns, template ms-proteomics v1.1.0 only (no Plasmodium organism template exists).

- Deposited vs annotated: PRIDE FTP (2021/02/PXD011724) holds 15 .raw files (AMA1 + 14 PF3D7_* gene IDs), each with .mgf and Mascot .txt, plus Pfalciparum3D7.fasta, README.txt and Search_parameters.txt. All 15 raw files are annotated, one row each, label-free, no fractionation. Peak lists and search outputs are not listed in comment[data file].
- Sample = one purified recombinant protein per run. source name, assay name and factor value[recombinant protein] are the protein ID taken from the file name (STATED by the submitter's file naming; the mapping to a specific construct/segment is not otherwise documented).
- Search settings from deposited Search_parameters.txt (PD 1.3.0.339 / Mascot): trypsin, 5 ppm precursor, 0.05 Da fragment, fixed Carbamidomethyl (C); variable Oxidation (M), Carbamyl (K), Deamidated (N,Q). Paper Methods: 5-15 ug protein, 8 M urea, 40 mM DTT, 80 mM IAA, in-solution trypsin/Lys-C mix (Promega), 60 min gradient, Q Exactive, MS1 70,000 / 380-1600 m/z, top 10, HCD NCE 28. Hence two cleavage-agent columns (Trypsin, Lys-C), DTT and IAA, HCD 28 NCE, MS1 range 380m/z-1600m/z.
- Acquisition = DDA (top-10 data-dependent, stated in paper).
- Instrument Q Exactive (MS:1001911) from the paper and PX record; NOT verified against raw-file headers (shell has no network; ~400-540 MB raws not opened). Q Exactive Plus/HF variants not excluded.

## Values left not available / not applicable
- organism part, cell type, disease, material type: not applicable (purified recombinant protein; no tissue/cell/disease). 
- Nothing left "not available".
- biological replicate 1 and technical replicate 1 for every run (one injection per protein; no replicates deposited).

## Stated vs INFERRED
- STATED: protein per file (file name), enzyme, reduction/alkylation reagents, instrument (paper), HCD/NCE, scan range, search tolerances and modifications (search file).
- INFERRED: organism = Plasmodium falciparum 3D7 (NCBITaxon:36329 verified in OLS) because the proteins are 3D7 antigens and the search DB is Pfalciparum3D7.fasta; the expression host was Expi293F (human HEK293-derived; a minority of KILchip proteins were from E. coli) and is not annotated, and the paper's search used a concatenated human + 3D7 DB whereas the deposited Search_parameters.txt names only Pfalciparum3D7. Dissociation method and NCE are from the paper, not raw files.

## Conflicts
- Linked paper cites a different accession: PMC6298441 states data were deposited as PXD011746 (MassIVE MSV000083144), not PXD011724. PXD011746 (same submitter and title, no linked publication) appears to be the original MassIVE deposit; PXD011724 is the 2021 PRIDE deposit (PRIDE record links the same paper). The PRIDE record title ends in a stray "7". Relationship between the two datasets (identical raw data or subset) was not verified.
- PRIDE modifications field lists MOD terms (carbamoylated, monohydroxylated, iodoacetamide derivatized, deamidated); consistent with the search file. Search_parameters.txt lists a single input raw named 1137300.raw, so it is a representative workflow template for all runs (README maps one .txt per raw).
- Paper reports MS identity confirmation for "the majority" of proteins; the deposited 15 are a subset.

## Validation
parse_sdrf validate-sdrf --template ms-proteomics --use_ols_cache_only: clean (ontology checks unavailable in this environment, so only structural validation ran; accessions Carbamyl UNIMOD:5, Deamidated UNIMOD:7, Lys-C MS:1001309, NCBITaxon:36329 verified manually in OLS). sdrf_review.py: [OK].

## Review status
Pending (not reviewed).

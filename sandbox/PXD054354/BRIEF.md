# PXD054354 SDRF annotation report

## Study
FhaA interactome in living mycobacteria (PX title). Paper: Rossello J et al., "FhaA plays a key role in mycobacterial polar elongation and asymmetric growth", mBio 2025, DOI 10.1128/mbio.02526-24, PMID 39835815, PMCID PMC11898655. Its Data availability statement cites PXD054354 (checked in the Europe PMC full-text XML), so the PX-linked paper is correct.

## Scope, evidence and decisions
sandbox, 10 rows (10 raw files x 1 label-free channel), template ms-proteomics only (bacterial sample, no organism template applies; the crosslinking template is for crosslinked-peptide identification, not used here because formaldehyde was applied in vivo before affinity purification only).

Deposited vs annotated (PX record datasetFiles; the PRIDE FTP listing timed out twice in the cloud browser, so the list comes from the PX PROXI record, saved in scratch/PXD054354/px_files.txt): 10 raw files = 170420_FhaA1/2/3, 160615_FhaA4/5, control_1..5. All 10 annotated. Non-raw deposits (FhaA1-5.txt, control1-5.txt PatternLab search outputs, 290316Msmeg_FhaA_streptagT-R.fasta) are not runs.

Design (STATED in Methods): M. smegmatis mc2155 overexpressing Strep-tagged M. tuberculosis FhaA vs control strain (mock), 5 replicates per strain, in vivo formaldehyde crosslinking 0.5% 20 min, Strep-Tactin affinity purification, in-solution digestion (10 mM DTT, 55 mM iodoacetamide, trypsin), EASY-nLC 1000 to LTQ Velos, DDA top 10, NCE 35, m/z 300-1800. PatternLab V5 search: trypsin, Met oxidation variable, Cys carbamidomethyl fixed, 800 ppm precursor tolerance, protein FDR <1%.
Sample type: FhaA-Strep strain = study sample, control strain = negative control (PRIDE:0000905), used also as factor value.

## Values left not available / not applicable
- fragment mass tolerance: not available (Methods give only 800 ppm precursor; the LTQ Velos ion-trap fragment tolerance is not stated).
- organism part, cell type, disease: not applicable (whole bacterial culture).
- Not used (no licensed column / not stated): strain (M. smegmatis mc2155 is in the paper text; characteristics[strain or breed] is not licensed by ms-proteomics), inducer, enrichment process.

## Stated vs INFERRED
- INFERRED: raw file number to biological replicate number (FhaA1..5, control_1..5 = replicates 1..5). The file names and the PatternLab outputs FhaA1-5/control1-5 suggest this, but no deposited table states it. FhaA1-3 are dated 170420 and FhaA4-5 160615, so replicates came from two acquisition dates; control_N and FhaA_N are not paired in any stated way.
- INFERRED: control strain identity (paper says only "control strain"; presumably M. smegmatis mc2155 with an empty/untagged vector, unstated).
- INFERRED: formaldehyde crosslinking applied to the control cultures as well (Methods describe one protocol; the text says mock extracts "submitted to the same purification protocol").
- Dissociation CID (MS:1000133) inferred from LTQ Velos linear ion trap with NCE 35; the paper says only "fragmentation".
- Instrument: LTQ Velos in paper and PX record agree; raw-file header was not read.
- The deposited PatternLab .txt search outputs were not opened (FTP listing unavailable), so the search mods come from the paper Methods, not from deposited search settings. PX record lists "monohydroxylated residue" and "iodoacetamide derivatized residue", consistent with the paper.
- Total-proteome gel-band runs mentioned in Methods (3 replicates, 4 gel pieces) are not among the deposited raw files.

## Conflicts
PX species lists "Mycobacterium tuberculosis complex" plus M. smegmatis; the samples are M. smegmatis (FhaA is only expressed as a tagged transgene), so only Mycolicibacterium smegmatis (NCBITaxon:1772; strain MC2 155 is NCBITaxon:246196) is annotated. Search database is M. smegmatis plus the tagged FhaA.

## Validation
parse_sdrf validate-sdrf --use_ols_cache_only --template ms-proteomics: clean (OLS online checks not installed, structural only). sdrf_review.py: [OK]. Accessions checked live in OLS: MS:1000855, MS:1000133, PRIDE:0000905, NCBITaxon:1772/246196, CHEBI:16842 / NCIT:C29744 formaldehyde.

## Review status
pending

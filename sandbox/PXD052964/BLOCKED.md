# PXD052964 - BLOCKED (runs cannot be assigned to samples)

PXD052964 ("Structural basis for the assembly of Mis18a/b core modules") is a human recombinant-protein MS study of the Mis18 complex on a timsTOF Pro, with 36 Bruker .d.zip runs: 12 sample IDs with three injections each. Nine IDs (MSCK54-74) were acquired in April 2024 and three (MSCK36-38) in May 2024. MaxQuant output is deposited for MSCK36 and MSCK37 only.

Reason: No source read says what MSCK54-74 contain, so 27 of the 36 runs have no sample. The project protocol describes only PhoX cross-linking, yet the April runs sit under a phospho-named acquisition folder and use a standard DDA-PASEF method, so whether they are cross-linked is open. MSCK36-38 use a PhoX cross-linking method, but nothing assigns them to the three described compositions (Mis18a/b; with PLK1; with PLK1 and HJURP-R2). Protein detection in MSCK36 and MSCK37 does not settle it.

Unblock: A sample table from the submitter giving, for each MSCK ID, protein composition, any mutation or phosphorylation state, cross-linker (or none) and concentration, enrichment, and replicate relationship.

Checked: PRIDE record and file list; MaxQuant parameters, summaries, protein groups and cross-link tables for MSCK36 and MSCK37; SampleInfo.xml from one injection of each of the 12 samples (HyStarMetadata.xml also downloaded for MSCK36-38); abstract of the linked paper (doi:10.1126/science.ado8270; full text paywalled, preprint not retrieved); the related EMBO Reports paper (PMC11315898), whose data are in PXD047345; the description of the related PXD053197.

https://www.ebi.ac.uk/pride/archive/projects/PXD052964

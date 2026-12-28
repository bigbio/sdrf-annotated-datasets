# PXD044267 BLOCKED

Reason: the deposit has 4 Bruker .d runs (Chile_peptide1/2/3-50ng and Chile_Anaskis-50ng) and no public source says how they relate to biological samples. Nothing states whether peptide1/2/3 are independent preparations, technical injections or different conditions (run numbers do not establish replicates). The Anisakis simplex sample is not described in the paper (no tissue, stage or preparation, no link to the study design), so a corpus-compliant organism part cannot be written for it.
Unblock: the submitter (Foster lab, UBC / Gonzalez lab, Univ. de Antofagasta) states the sample-to-run map: what peptide1/2/3 are (biological replicates or injections of one shaving sample) and what the Anisakis sample is (organism part/stage).

Public sources checked:
- PRIDE project record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD044267 (and /files/all)
- Paper (PMID 38495650, PMC10941204, Front Cell Infect Microbiol 2024): Methods describe AGS cells incubated with T. cruzi trypomastigote lysate, trypsin shaving, in-gel digestion, timsTOF Pro2 diaPASEF; no replicate counts or run mapping for the MS data; Anisakis peptides mentioned in one sentence only.
- Supplement via BioStudies S-EPMC10941204 (Presentation_1.pdf, Table_1.xlsx, Table_2.xlsx): file download refused/404 (Europe PMC supplementaryFiles returned HTTP 500; BioStudies Files/ listing empty). Not worked around.
- Deposited DIA-NN archives DIA_Tcruzi-3db.zip and DIA_Anisakis.zip (small members only, range-read): report.log.txt, report.stats.tsv, results xlsx. They give search settings (Trypsin K*,R*, 1 missed cleavage, Carbamidomethyl fixed, Oxidation M variable, auto mass accuracy, diaPASEF) but no sample information. Three peptide runs were searched together, Anisakis alone.
- datasets/ and sandbox/ of sdrf-annotated-datasets: no existing PXD044267 entry.

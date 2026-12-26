# PXD041389 - blocked (no run-to-group/tissue map)

Maternal micronutrient deficiency mouse model (Holani et al. 2024, PMID 38307490, DOI 10.1016/j.jcmgh.2024.01.018, PMC10973814).
40 Bruker .d archives (DAR) covering colon and ileum epithelium of CON and LM pups, label free.

No source says which run is colon or ileum, CON or LM, or which pup. Exhausted: PRIDE record and file list; full text
(PMC OA package has no supplement files); Ravi_txt.zip experimentalDesignTemplate.txt, summary.txt, parameters.txt and mqpar.xml
(experiments are only R01..R40); SampleInfo.xml inside Ravi_01 .d archive (SampleID "Ravi_01" only, tray position C1).
No code repository is linked. Organism part (colon vs ileum) is therefore unknown per run, so no SDRF was built.

To unblock: the authors' sample list (Ravi_NN / tray position -> tissue, diet group, mouse).

Noted: the paper's proteomics Methods (Orbitrap Exploris 480, MaxQuant 2.1.0.0) conflict with the deposit (Bruker Impact II,
.d with analysis.baf, HyStar 5.0.37, method Top20_18Hz; MaxQuant 1.6.17.0, Trypsin/P specificity, Carbamidomethyl C fixed,
Oxidation M and protein N-term Acetyl variable, 10 ppm precursor, TOF 40 ppm).

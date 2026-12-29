# PXD040115 blocked

Reason: No source says which gel (control or one of the four extract treatments, or which replicate) each excised 2-DE spot came from, so the exposure and the biological replicate of the 36 Mascot result files cannot be assigned (biological replicate accepts only an integer or 'pooled').

Unblock: The submitter gives, for each spot file, the treatment group and replicate culture (or pool) of the MS-preparative gel it was cut from.

Looked at: PRIDE project record and file list (36 Mascot result XML, 36 peak lists); the headers of the result XMLs; the article (doi:10.1016/j.scitotenv.2023.164651, repository copy at usiena-air.unisi.it), methods sections 2.3-2.5, results 3.2 and Table 1; supplementary tables mmc1.xlsx (Table S1, mean %V per spot and treatment) and mmc2.xlsx (enrichment terms). Table S1 gives abundance per treatment, not the gel a spot was picked from.

Notes for a later annotation:
- Organism Rattus norvegicus, cell line H4IIE (rat hepatoma); Bruker Autoflex Speed; peptide mass fingerprinting; trypsin, 1 missed cleavage.
- Result headers differ per file: 19 files 20 ppm, 15 files 50 ppm, 2 files 100 ppm; 6 of the 50 ppm files use fixed Carboxymethyl (C), the rest Carbamidomethyl (C); Oxidation (M) variable in all. The paper states 50 ppm and carbamidomethylation.

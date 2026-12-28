# PXD009852: BLOCKED

Reason: no-sample-map. No source states what was loaded on the preparative gel(s) from which the spots were picked, so no raw file can be assigned to a biological extract or condition (homeostatic or regenerating, with or without CdCl2). The design has four conditions with four 2D-DIGE replicates each and a Cy2 pooled internal standard; the paper says only that 251 spots were picked based on fold change and 'proper matching with preparative spot maps'. The spot report maps spots to raw files, and the raw header descriptions give spot number, investigator, organism and a date, but no condition, gel or extract.
Unblock: Submitter states what was loaded on each preparative gel (a pool of all four conditions, or a particular condition and replicate) and, if there were several gels, which spot came from which. A single pooled preparative gel would make every raw file a fraction (gel spot) of one pooled sample.

Study: Schmidtea mediterranea (asexual strain), whole animals, 2D-DIGE; 259 raw files (LTQ Orbitrap Velos Pro), one per picked gel spot (including reruns and spots the report marks 'negatief'). Publication: PMID 29967069, PMC6176991.

Sources checked
- PRIDE project record and full file list (1741 files).
- Full text (Methods 2D-DIGE, Fig. 3) and supplement PDF text: no statement of the preparative gel content.
- PeptideReportforSpot001tot251.xlsx: spot to raw file only; no condition or gel column.
- Header descriptions of all 259 raw files: 'Spot N Andromeda Van Roten BIO UHasselt Platworm Schidtea mediterranea dg <date>'.
- One mzid (VelosPro1852-01): search settings only.

No SDRF was written: the condition factors could not be filled for any run without guessing.

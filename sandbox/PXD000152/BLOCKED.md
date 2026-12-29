Reason: no-channel-map - the triple SILAC arginine channels (12C6, 13C6, 13C6 15N4) cannot be assigned to human granzyme H, mouse granzyme C or the third condition in either experiment (YAC-1, K562).
Unblock: a curator reads the Methods and supplement of doi:10.1074/mcp.M113.028670 (PMC3790301) in a browser, or asks the submitter, for the label-to-treatment assignment per cell line.

Sources checked
- PRIDE project record and full file list (234 files: 85 .raw.rar, 141 Mascot .dat, mzTab, PRIDE XML, MGF, two merge files). No design table or sample sheet.
- Publication: abstract only (NCBI efetch). Full text and supplement were refused or bot-protected; see "unavailable" in PXD000152.evidence.json.
- First 10 kB of all 141 .dat files (evidence/mascot_dat_headers.txt): job titles "hGrH-vs-mGrC-<YAC1|K562>-SILAC-SCX-Mox-...-<C12|C13|C13N15>"; no treatment per label.
- mzTab metadata of both PRIDE assays: no label-to-treatment statement; sample given as "mouse" only.
- Ghent Biblio (server error), TOPPR (not found), a related open-access paper from the same group (PMC4169252, different experiment).

What is established (for a later run)
- Two experiments: "504" mouse YAC-1 (42 raw files) and "507" human K562 (43 raw files, including one 28__2moxAFAMMa file); name tokens 20/24/28, then 1-8, 1post, 2post and Met-sulfoxide (mox) reruns.
- Mascot: semi Arg-C/P, 1 missed cleavage, 0.2 Da / 0.1 Da; fixed Acetyl:2H(3) (K), Carbamidomethyl (C), Oxidation (M), plus Label:13C(6) or 13C(6)15N(4) (R) in the labelled searches; variable Acetyl and Acetyl:2H(3) (N-term), Deamidated (NQ), Gln->pyro-Glu, Pyro-carbamidomethyl (N-term C).

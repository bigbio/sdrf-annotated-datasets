# PXD011629: BLOCKED (human cell line / organism part per run not established)

## Study
IP-MS target identification for monoclonal antibodies from the PETAL library. Each run is a gel band from
an immunoprecipitation with one antibody. Human cell-line fractions, zebrafish and maize.
Wang et al., Sci Adv 2020, 6:eaax2271. PMID 32195335, PMC7065887, doi:10.1126/sciadv.aax2271.
PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD011629

202 run files: 189 Thermo .raw and 13 Bruker .baf. Each has one deposited .mzid.gz.
By search database: 190 human, 6 zebrafish, 6 maize.

## Reason
No retrieved source says which human cell line (or membrane/nuclear fraction) each antibody was used on.
- The paper names PC9, HepG2, THP-1 and Jurkat for the membrane and nuclear proteome screens (Results),
  but does not assign them to runs.
- Run names, mzid files (search database, paths, search titles) and the raw-header strings inspected do not name a cell line.
- Without the cell line, `characteristics[organism part]` is `not available` on the 190 human rows. The corpus
  curation rule (`sdrf-tools rules`, organism-part) treats that as a blocker.

The paper's Tables S4 ("PETAL-screened protein targets from human cell lines") and S5 ("Summary table for
mAbs screened from human cell...") are the likely source of the mapping. Their content was not seen.

## Tried
- Europe PMC full text (retrieved).
- Europe PMC supplementaryFiles: a first request returned HTTP 500, a retry returned the supplementary PDF and
  movies, with no Excel tables. Later requests (for inline figure images) returned HTTP 500.
- Publisher (science.org) supplement: HTTP 403. Not pursued further.
- bioRxiv preprint (doi:10.1101/553339) supplement page: HTTP 429 (Cloudflare 1015), twice. Not pursued further.
- figshare and Zenodo searches for the DOI / article ID: nothing found.
- PRIDE file list: no design or sample sheet.
- All 202 mzid files; the first 256 KB of the 189 .raw files.

## What would unblock it
Table S4/S5 (from https://doi.org/10.1126/sciadv.aax2271, downloaded by a person) or a submitter run sheet
giving, per antibody or run: cell line, fraction (MEM/NUC/whole cell). Check that the tables do cover all 190
human runs: the paper counts 149 membrane and 55 nuclear antibodies.

## Notes for a later annotation
No SDRF is deposited here: without evidence and provenance records, the exploratory draft was not included.

Open points to settle before promotion:
- Organism, tolerances and modifications come from each run's mzid where it records them (Mascot runs).
  The Proteome Discoverer mzid files record neither, so those rows take modifications and tolerances from the
  paper's Methods (Orbitrap Fusion Lumos fragment tolerance not stated: `not available`).
- Instrument comes from raw headers: Q Exactive HF, Orbitrap Velos Pro, Orbitrap Fusion Lumos (zebrafish) and
  Orbitrap Elite (2 files). The paper names only the first two. VLS12236.raw showed no model string in the part
  read and was assigned Velos Pro by analogy with the other VLS files.
- The 13 .baf files have only the generic Bruker instrument term (Mascot comments say "Qtof"). A bare .baf is
  also an incomplete Bruker acquisition folder.
- Zebrafish organism part `heart` (6 LUM runs) rests on the paper's zebrafish heart experiment (six antibodies,
  six runs) and the PRIDE record. Maize `seed` rests on the maize seed experiment (DAP3/DAP17; stage per run
  not known).
- Source names assume each run is a distinct IP product. Antibody Pb8074 appears in two runs (NPM1, CREBBP);
  whether they share an IP is not known. Pb27552 appears once with human and once with zebrafish lysate.
- `characteristics[cell line]`, `characteristics[antibody]` and `factor value[antibody]` are custom columns.
  Species and cell-line templates are not applied.
- Dissociation method and MS2 analyzer are not filled.

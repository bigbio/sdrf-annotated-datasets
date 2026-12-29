# PXD081253: not ready for datasets/

**Why it is held:** blocked after repair: no source states the preparation design behind replicate IDs 1-3

The text below is the annotating agent's report from before review.

# PXD081253

Status: BLOCKED. Do not submit this SDRF.

Blocker (external review, open): no source states the culture or preparation design behind the replicate IDs 1-3 per group. Checked: PRIDE record, vendor report and repeat_list, Europe PMC (no publication found). Needed from the submitter: whether the three vesicle samples per group come from independent cultures/preparations.

Repair pass: HCD now MS:1000422; DTT and IAA columns added; drug dose and time added to treatment; evidence claim c19 corrected. The draft SDRF is kept for use once the blocker is resolved. `sdrf-tools rules` crashes from the installed package (missing data file) and was run from the checkout.

- 9 rows, 9 raw files, 3 groups x 3: untreated BEVs (N7-9), Dox-BEVs (D4-6), doxorubicin+apatinib vesicles "VICIs" (D_A1-3). Mouse 4T1 cell-derived nanovesicles made by membrane extrusion. DIA, Orbitrap Exploris 480, label free.
- Templates: ms-proteomics 2.0.0, vertebrates 1.1.0, cell-lines 1.1.0, dia-acquisition 1.1.0 (chosen: mouse cell line, DIA).
- Validation: parse_sdrf passes (live and cache only; warnings for free-text treatment/strain terms and missing technical replicate); rules, reconcile, structure, openms conversion, schema-check and manifest coverage pass. See PXD081253.validation.txt.
- Replicate caveat: the vendor report in the deposit (cloud_report) states 9 samples, 3 groups x 3 replicates. It does not say "biological" or describe independent cultures.
- PRIDE disagrees with raw/search output: instrument LTQ (raw: Exploris 480); NCE 27 (raw: 28); MS1 350-1400 (raw: 450-850); organism also lists human.
- The search used Trypsin/P (1 missed cleavage); the SDRF records the digest protease Trypsin. Only fixed carbamidomethyl (C); N-term Met excision is a search option.
- Not available / omitted: cell type, mass tolerances, technical replicate, publication.

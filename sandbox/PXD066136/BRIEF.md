# PXD066136 SDRF annotation report

## Study
Lipid nanoparticles enhance lipid metabolism in a model symbiotic cnidarian (Exaiptasia diaphana, NZ1 strain; Victoria University of Wellington). Paper: Laurent et al., "Liposome supplementation enhances host metabolism in a model symbiotic cnidarian", Mar Life Sci Technol 2026 8(4):1059-1073, PMID 43100945, PMCID PMC13809542, DOI 10.1007/s42995-026-00418-w (open access). The paper's Data Availability statement cites PXD066136, so the PX link is correct. Note the paper says "liposome" where the PRIDE record says "lipid nanoparticle".

## Scope, evidence and decisions
sandbox, 40 rows x 35 columns (40 raw files, label-free DDA, 1 raw = 1 animal, one row per file).

Deposited vs annotated: PX JSON (ProteomeCentral PROXI) and the PRIDE API `files/all` list the same 40 `.raw` files (AL1-5, AH1-5, ALL1-5, AHL1-5, BL1-5, BH1-5, BLL1-5, BHL1-5), all about 2.2-2.4 GB; all 40 are annotated. Other deposited files (FragPipe `combined_*.tsv`, `msstats.csv`, `experiment_annotation.tsv`, `fragger.params`, `fragpipe.workflow`, `combined.prot.xml`, the FASTA and the `.meth` file) are search outputs, not runs.

Design (paper Methods, STATED): symbiotic vs aposymbiotic (menthol-bleached) anemones x with/without liposome supplementation x low (1 Artemia/week) vs high (2/week) feeding; 5 animals per condition sampled for proteomics = 8 conditions x 5 = 40. Liposome: 0.1 mL for 1 h, three times daily, 3 days/week, 4 weeks. Strain NZ1 and adult stage are paper-stated.

Technical (STATED in PRIDE protocols): Ultimate 3000 + 50 cm C18, 75 min gradient; "Lumos Tribrid" (PRIDE instrument field: Orbitrap Fusion Lumos MS:1002732; raw header NOT checked, no network for range reads); 120,000 resolution, top 20, scan range 375-1400, CID with ion-trap fragments. Trypsin digest (FASP), reduction with beta-mercaptoethanol, alkylation with 20 mM acrylamide (so Cys carries propionamide, +71.037). Search (deposited `fragger.params`, which agrees with the PRIDE data-processing text): stricttrypsin KR, 2 missed cleavages, 20 ppm precursor and 20 ppm fragment, fixed `add_C_cysteine = 71.03712` (Propionamide UNIMOD:24), variable Oxidation M (15.9949) and protein N-term acetyl (42.0106 `[^`). Quantification MaxLFQ (LFQ, label free sample).

Column choices: templates ms-proteomics v1.1.0 + invertebrates v1.1.0 (needs disease, developmental stage, strain). Symbiotic state, liposome and feeding are all recorded in `characteristics[treatment]` (licensed) and repeated as three factor value columns (last). Disease = `normal` (healthy animals; not PATO-verified live, same as prior files).

Ontology checks done live in OLS: NCBITaxon:2652724 Exaiptasia diaphana; BTO:0001489 whole body (value written as bare label "whole body", the same term PRIDE registers); UNIMOD:24 Propionamide; MS:1000133 collision-induced dissociation; PRIDE:0000610 Beta-mercaptoethanol (BME); PRIDE:0000603 Acrylamide (AA). Reused from prior accepted files without re-check: MS:1001251 Trypsin, PRIDE:0000627 DDA, UNIMOD:35, UNIMOD:1, PATO normal. MS:1002732 comes from the PRIDE/PX record.

## Values left not available / not applicable
- cell type: not applicable (whole-animal homogenate).
- collision energy: not available (CID energy not stated in the Methods or the readable deposit; the `.meth` file in the deposit was not read).
- Not filled (optional columns): fractionation (none), tissue supergroup, sampling time.

## Stated vs INFERRED
- INFERRED (the open point that makes this sandbox): the raw file name codes are not defined in the paper, the PRIDE text or any readable deposited file. Mapping used: first letter A = aposymbiotic, B = symbiotic; second letter L/H = low/high feeding; trailing "L" (ALL, AHL, BLL, BHL) = liposome; digit = animal 1-5. The 2x2x2x5 = 40 structure matches the paper exactly and the codes fit it, but which of A/B is the symbiotic arm is an assumption (A = Apo first, B = Breviolum). The authoritative key is probably `experiment_annotation.tsv` (2,257 bytes, FragPipe condition/bioreplicate per file), which the cloud browser could only download, not display, so it could not be read. A reviewer able to read it should confirm or overturn the mapping.
- Biological replicate = digit in the file name (1-5); each file is a different animal, source name is unique per file.
- Instrument model taken from PRIDE/PX plus paper "Lumos Tribrid", not from the raw header.

## Conflicts
- Title/abstract wording "lipid nanoparticles" (PRIDE) vs "liposomes" (paper): same treatment, noted in the treatment text as "liposome supplementation".
- PRIDE `identifiedPTMStrings` lists S-carboxamidoethyl-L-cysteine (propionamide), acetylation and hydroxylation (oxidation), consistent with the deposited search.
- Ontology validation by parse_sdrf ran structurally only (OLS dependencies not installed offline); the shared CI gate `sdrf_review.py` prints [OK].

## Review status
pending

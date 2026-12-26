# PXD058007: not ready for datasets/

**Why it is held:** sandbox: main, DIA and peptides passed review, but liver is blocked (nothing states what L5 and L11 are), so 6 of 25 raw files are uncovered; AGENTS.md sends incomplete datasets to sandbox/

The text below is the annotating agent's report from before review.

# PXD058007 annotation report

## Repair pass (after external review)

Status: main and DIA repaired, awaiting re-review. Liver BLOCKED. Peptides unchanged (passed review).

- Liver (moved to blocked/): no source says what L5 and L11 are (paper, supplement, search summary.txt, raw sequence header
  checked), so their separate source names and biological replicates 1/2 are unsupported. Finding deferred; do not submit.
  Its 6 raw files are therefore not claimed by any deliverable SDRF (19 of 25 are). The authors need to say what L5 and L11
  are and which diet dose each received. The liver rows and claims described below are not deliverables.
- Modifications restored in main, liver and DIA (build kept only the last of repeated runs.tsv columns). Verified against
  summary.txt of the four MaxQuant searches. DIA: N-terminal propionyl (from the EpiProfile code linked in the paper) and
  the me2, me3, crotonyl and phospho marks quantified in data_s2 were added as well.
- reconcile still reports organism_contradicted for Homo sapiens (main, DIA): it reads protocol prose only; PRIDE and the
  paper include 293T cells. sdrf-tools rules has no finding.
- The sections below are from the first pass.

Sin et al., Sci. Adv. 2025, doi 10.1126/sciadv.adv1071 (PMC12124360). Lysine sorbylation.

25 raw files in four SDRFs (each with evidence, provenance and validation files); together they claim every raw file once.

| file | rows | content | templates |
|---|---|---|---|
| PXD058007.sdrf.tsv | 8 | DDA: 293T histones (4 gel-band fractions), RAW 264.7 histones (3), RAW 264.7 anti-Ksor peptide IP (1) | ms-proteomics, cell-lines |
| PXD058007-liver.sdrf.tsv | 6 | DDA: mouse liver histones, animals L5 and L11, 3 gel fractions each | ms-proteomics, vertebrates |
| PXD058007-peptides.sdrf.tsv | 5 | targeted MS2: synthetic peptides in in vitro sorbylation reactions | ms-proteomics |
| PXD058007-DIA.sdrf.tsv | 6 | DIA: 293T histones, 0 and 10 mM sorbate, biological replicates N=3 (Fig. S6, data S2) | ms-proteomics, cell-lines, dia-acquisition |

Validation: parse_sdrf (live and cache only), structure and rules pass for all four. reconcile passes for the liver file only:
in the others it flags Homo sapiens (PRIDE and the paper do include human 293T and human sequences) and, for the peptides,
a missing trypsin digest (they were not digested).

Open items
- Sorbate dose (0.1% or 0.5%) of L5 and L11 is not stated; that they are two animals is inferred from the MaxQuant experiment names.
- Precursor tolerance not reported; fragment tolerance absent for DIA and targeted runs.
- Enzyme recorded as trypsin; MaxQuant searched Trypsin/P.
- Sorbylation has no Unimod entry and is written as a custom modification.
- Review status: REVIEW_PENDING_EXTERNAL.

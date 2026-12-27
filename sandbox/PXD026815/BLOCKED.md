# PXD026815 BLOCKED: run-to-condition map not established

Dataset: BEAS-2B native lysates, interferon-alpha / interferon-beta / vehicle, 3CLpro vs inactive C145A,
heavy/light dimethyl labelling, TAILS and preTAILS, Bruker Impact II, 36 raw runs (18 TAILS + 18 preTAILS, each ACN and MeOH dopant).

## Reason
The 18 TAILS runs and 18 preTAILS runs (named TAILS1..9 / pret1..9, ACN and MeOH) cannot be assigned to
Control 1-3, IFNa 1-3 or IFNb 1-3 from any public source I could read.
- PRIDE record and paper: give only N = 3 per treatment (9 experiments); no run-to-treatment table.
- Supplement (mmc4 / mmc5 / mmc6, Europe PMC / Elsevier): the quantification tables label columns "Control 1..3, IFNa 1..3, IFNb 1..3"
  (Exp1-9) but never state which raw file belongs to which Exp. The Scaffold spectrum reports list the run names
  with generic "BioSample 1..18" and "Uncategorized Sample".
- A statistical check (peptides quantified in few experiments versus the runs where Scaffold identified them) enriches the diagonal
  (run N with Exp N) only weakly and for some runs only (runs 1, 3, 7, 9); runs 2, 4, 5, 6, 8 are not resolved.
  Run suffixes or numbering do not establish biological replicates or conditions (brief rule), so identity mapping is an inference, not evidence.
- Each Exp pairs a TAILS and a preTAILS run from the same pooled sample, and the ACN/MeOH pair is a dopant technical repeat; which
  treatment arm each belongs to is again only implied by column order.
- Raw files are 3-7 GB each (Bruker .d zip); headers do not carry the treatment.
- Conflict also noted: paper and PRIDE say 18 h interferon treatment, supplement legend says 24 h.

## What would unblock
- A run-to-sample sheet from the submitter (Yoan Machado / Overall lab), or a Skyline document / Scaffold .sfd listing sample names, or
  explicit confirmation that run number N = Exp N = Control1-3, IFNa1-3, IFNb1-3 in order.
- With that, annotate as one SDRF (36 rows): organism Homo sapiens, cell line BEAS-2B (CVCL_0168), cell type epithelial, organism part bronchus,
  instrument Bruker Impact II (maXis-family Q-TOF), trypsin (Arg-C semi-specific N-ragged search), NEM Cys fixed, dimethyl light/heavy labels as variable,
  factor value[treatment] = IFN-alpha / IFN-beta / vehicle, 3CLpro vs C145A as pooled labelled channels per run.

## Evidence used
PXD026815 PRIDE record and file list; PMC8501228 (PMID 34672947, doi 10.1016/j.celrep.2021.109892); supplements mmc1, mmc4-mmc7 (Elsevier CDN for the same article).

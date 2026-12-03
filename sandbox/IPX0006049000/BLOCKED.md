# BLOCKED: PXD040679 / IPX0006049000 — no valid SDRF could be built

Serum proteomics under S-ketamine treatment with slow-wave-sleep change (Zhang T et al., Nat Sci
Sleep 2023; PMID 37954026; PMC10637210; open access).

## Why this is blocked

The paper's **Methods** describe **multiplexed TMT** proteomics of **20 serum samples**, but its
**Results and Figure 2 describe label-free proteomics** — the two descriptions conflict, so the
method actually used for the deposited files is unresolved. The 20 samples are Supplementary Table 1:
Bottom 10 = all Group C/placebo; Top 10 = all Group S/S-ketamine; they were pooled and separated
into **15 C18 fractions**. The deposited record contains **27 `.raw` files** named with
internal IDs (`HFX4_FFRA22H000782-2A..7A`, `HFX4_FFRA22H000785-2A`,
`HFX4_FZPR220034841-1A..860-1A`) and no group or channel token.

Required mappings that are missing:

1. **TMT channel -> sample** for each raw run (which channel carries which patient).
2. **File -> sample/group**: the raw IDs cannot be assigned to Group C vs Group S; the supplement
   gives only aggregate statistics, not a per-patient/table of file IDs.
3. **Fraction/run structure**: whether the 27 runs are TMT plexes, fractions, or a mixture.

Without (1) and (2) an SDRF would fabricate channel identities and group assignments. The prior
local annotation (`annotations/PXD040679.sdrf.tsv`) used label-free and no group, which contradicts
the paper's Methods (though the paper's Results and Figure 2 describe label-free proteomics).

## What is verified

- *Homo sapiens*, serum, Q Exactive HF-X.
- Randomized controlled trial, S-ketamine vs placebo.
- 20 samples selected for proteomics: 10 Group C (bottom N3) + 10 Group S (top N3).
- 15 C18 fractions.
- **Method conflict**: the Methods say TMT; the Results and Figure 2 describe label-free. Neither is
  confirmed for the deposited files.

## What would unblock

- Confirmation of the actual method (TMT vs label-free) and, if TMT, the reagent and plex size.
- The TMT channel/sample map (MaxQuant `mqpar.xml` / TMT design table / iProX sample sheet).
- The per-sample group table (patient ID -> Group C/S and N3 stratum).
- The file -> sample/channel/fraction mapping (search output or submitter sheet).

Then a proper SDRF can be built (20 samples, fractions; the TMT reagent and plex size must be
confirmed — 10-plex is not stated in the deposit), validated and
submitted to `datasets/IPX0006049000/`. The publication alone cannot supply the mapping.

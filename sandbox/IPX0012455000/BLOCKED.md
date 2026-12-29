# BLOCKED: IPX0012455000 — sandbox draft, do not promote yet

This folder holds a work-in-progress SDRF pair for PXD066197 (iProX IPX0012455000). It passes
`parse_sdrf validate-sdrf`, `sdrf-tools structure` and `sdrf-tools check`, but several
per-sample and search-parameter values cannot be verified from an accessible primary source.
It is therefore parked under `sandbox/` and must not be promoted to `datasets/` until the
items below are confirmed.

## Files

| file | content | shape |
|---|---|---|
| `IPX0012455000-proteome.sdrf.tsv` | total proteome, HD368LQ, 10 fractions | 270 rows x 31 columns |
| `IPX0012455000-phospho.sdrf.tsv` | phosphoproteome, HD368LPST, 2 fractions | 54 rows x 33 columns |

27 unique mouse samples (3 age groups x 3 infection groups x 3 mice); the 7 duplicate raw
uploads (1 proteome ` - 副本`, 6 phospho files with trailing spaces in the sample prefix) are
excluded.

## Verified from the accessible record

- C57BL/6N mice, n = 3/group, lung tissue, day 4 post-infection (ProteomeXchange description).
- Three arms per age: PBS controls (`pyp`/`pmp`/`pop`; the description maps these to young /
  adult-aged / elderly), SARS-CoV-2 Beta variant (B.1.351), and influenza virus.
- Proteome: 10 fractions per sample; phospho: 2 fractions per sample.
- Instrument: Orbitrap Exploris 240.
- Phospho layer: the ProteomeXchange ModificationList records phosphorylated residue
  (MOD:00696), encoded as `NT=Phospho;AC=UNIMOD:21;TA=S,T,Y;MT=Variable`.
- Per-sample file map: every `comment[data file]` matches a deposited raw name verbatim.

## Provisional — needs confirmation before promotion

1. **Virus token mapping.** The description names SARS-CoV-2 Beta and influenza virus and the
   PBS controls, but never states whether token `8` is SARS-CoV-2 or influenza. The files use
   `8 = SARS-CoV-2`, `c = influenza`, carried from the prior local annotation and the paper
   citation. If reversed, the primary factor is wrong for 180 proteome rows and 36 phospho rows.
2. **Exact ages.** Only young / adult-aged / elderly are in the accessible record; `8W`, `7M`,
   `19M` are carried from the prior annotation/paper.
3. **Search parameters.** Digest enzyme (Trypsin), search modifications
   (Carbamidomethyl/Oxidation/Acetyl), dissociation (HCD), label-free status and DDA are not in
   the deposit; they are carried from the prior annotation/paper. `sdrf-tools reconcile` reports
   `cleavage_agent_unsupported` accordingly.
4. **Mass tolerances.** Not reported anywhere accessible; both are `not available`, so
   `parse_sdrf convert-openms` cannot convert these files as-is.
5. **Sex.** Not stated for the donor mice; no `characteristics[sex]` column is declared.

## Why it is blocked

The associated publication (PMID 41378745, DOI 10.1002/jmv.70730, J Med Virol 2025) is
paywalled: Wiley returns HTTP 403, Unpaywall/OpenAlex report no open-access copy, and Europe PMC
has no PMC full text. The iProX sample sheet and file downloads require login or are unreachable
from the annotating host. No accessible primary source resolves items 1-4.

## Independent review verdicts

Both SDRFs were reviewed in fresh, isolated contexts:

- `IPX0012455000-proteome.sdrf.tsv` — **FAIL**: 1 blocker (infection token mapping unverified) and
  3 important findings (ages, search parameters, infection ontology/disease handling).
- `IPX0012455000-phospho.sdrf.tsv` — **FAIL**: 4 important findings (ages, infection mapping,
  search parameters, publication provenance); no blocker.

## What would unblock

- The paper's Methods / Supplementary Information confirming the token-to-virus map, the exact
  ages, the digest enzyme, search modifications and activation method; or
- The iProX sample sheet / MaxQuant `mqpar.xml` / `summary.txt` with per-sample group names and
  search parameters.

Once confirmed, correct the values, re-run validation and a fresh independent review, then
promote the folder to `datasets/` with `git mv`.

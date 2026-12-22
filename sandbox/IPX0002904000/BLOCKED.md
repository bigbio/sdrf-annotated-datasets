# IPX0002904000 (PXD024899)

BLOCKED: the iTRAQ channel-to-sample assignment cannot be derived. The paper labels the six
samples X1–X6 but never maps those labels to reporter-ion masses, and the deposited quantitative
data are equally consistent with two opposite assignments. No SDRF is provided.

- iProX: IPX0002904000 — https://www.iprox.cn/page/project.html?id=IPX0002904000
- ProteomeXchange: PXD024899 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD024899
- Publication: Xiao K et al., *Front Genet* 2021;12:653725, doi:10.3389/fgene.2021.653725
  (PMID 34354732, PMC8329961, open access).
- Organism: Homo sapiens, A549 lung cancer cells. Instrument (paper): TripleTOF 5600+.
- Design (paper): three NC and three ACE2-overexpression replicates, iTRAQ 8-plex kit, samples
  labelled NC-1…3 = X1…X3 and ACE2-1…3 = X4…X6.

## What is deposited

- One iTRAQ run `20200820-PG1-20060011_6iTRAQ`, split into 15 Sciex `.wiff`/`.wiff.scan` fraction
  pairs (`f1`…`f15`).
- Six ProteinPilot `ProteinSummary-113/-114/-115/-116/-119/-121.txt` and six `PeptideSummary`
  files, i.e. the six used reporter channels are 113, 114, 115, 116, 119 and 121.
- No design file, no sample-to-channel table, no `mqpar`/search-parameter file with sample labels.

## Why blocked

1. **X1–X6 is not a reporter mass.** The paper's labels are kit labels; nothing states whether
   X1…X6 correspond to 113…121 in ascending or descending order.
2. **The quantitative data are degenerate.** In `ProteinSummary-113` the ACE2 protein is ~1.1 and
   ~1.18 in the 114 and 115 channels but 0.035, 0.061 and 0.051 in 116, 119 and 121. Because ACE2
   must be high in the overexpression arm, the high channels are one of {113,114,115} or
   {116,119,121}. The data fit both "ratio = numerator/denominator with ascending X" and
   "ratio = denominator/numerator with descending X"; the two readings assign NC and OE to
   opposite channel sets.
3. **The fraction count also disagrees.** The paper says the fractions were combined into 12;
   the deposit provides 15 (`f1`…`f15`), with no fraction-to-sample statement beyond the single
   pooled iTRAQ run.

Inventing the channel map would silently invert every NC-vs-OE ratio.

## What would unblock it

- The iTRAQ kit tube → reporter mass → sample table (or the ProteinPilot sample/group assignment),
  plus the fraction combination scheme actually used.

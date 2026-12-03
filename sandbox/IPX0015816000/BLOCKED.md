# IPX0015816000 (PXD074981) — BLOCKED

- iProX: IPX0015816000 — https://www.iprox.cn/page/project.html?id=IPX0015816000
- ProteomeXchange: PXD074981 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD074981
- Publication: doi:10.1021/acs.analchem.5c07989 (Anal Chem 2026, PMID 41786503) — not open access

## Status

**BLOCKED — no SDRF generated.** The run-name design cannot be decoded and the deposited search
outputs are not retrievable.

## Dataset

Aptamer-mediated proximity labeling (ApMPL) of cell-membrane protein interactomes; label-free,
Q Exactive HF-X top10 DDA, MaxQuant 2.2.0.5 (Trypsin/P, Carbamidomethyl C fixed, protein N-term
acetyl + Met oxidation variable, LFQ). 45 deposited raw files in one iProX subproject.

## Why it is blocked

1. **The 45 run names encode an undefined design.** They use five group letters (A, C, F, S, con),
   three value tokens (1, 3t, 10t), a Dox modifier and three numeric batch prefixes (5305, 5350,
   R4055). The same apparent condition is spelled several ways across batches (A-3t-1,
   5305-A-3t1; A-3t-Dox-1, A-3t-Dox1, 5305-A-3t_Dox1), so it cannot even be determined which runs
   are technical re-injections of one sample and which are distinct samples.
2. **The publication is closed access.** PMID 41786503 / doi:10.1021/acs.analchem.5c07989 is not OA
   and has no PMCID; pubs.acs.org returns 403 and no preprint exists. The abstract establishes the
   biology (nucleolin model target, PTK7 and FGFR2 for versatility, normal versus apoptotic state)
   but never maps run names.
3. **The deposited files are not retrievable.** The iProX download hosts fail TLS from this host and
   the www.iprox.cn file endpoint redirects to a CAS login, so the MaxQuant outputs — the only
   place a sample-to-run map could survive — could not be read.
4. **The deposit contradicts its own summary.** The record states "9 data sets, of which 8 sets
   contain 6 mass spectrometry data points, and 1 set contains 4" (= 52 data points), but only 45
   raw files are deposited.

## Sources exhausted

- iProX project and subproject records (title, description, protocols, all 45 file names)
- Europe PMC (title/keyword searches; core record not OA, no PMCID) and Crossref metadata
- ACS landing page (HTTP 403) and bioRxiv search (403, no preprint)
- iProX download hosts (download.iprox.org, download.iprox.cn: TLS failure) and the www.iprox.cn
  file API (redirects to CAS login)

## What would unblock it

The paper's Methods and Supporting Information, or any sample sheet, defining what A, C, F, S and
con denote; what 1, 3t and 10t measure; which runs are Dox-treated and which are re-injections; and
the reason for 45 deposited runs versus the stated 52 data points.

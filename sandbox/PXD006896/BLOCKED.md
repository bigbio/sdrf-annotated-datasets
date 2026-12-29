# PXD006896: BLOCKED. This file belongs in sandbox/, not datasets/

The SDRF here has the corrections that sources support. The sample design is still not established, so
passing validation does not make it a canonical annotation. No independent review of this revision has
been done.

| # | Problem | Source that shows it | What would unblock it |
|---|---|---|---|
| 1 | No genotype (Wt1 heterozygous or control) for any run, so no factor value or disease | Supplemental Table 3 (mmc12.xlsx) gives group-level statistics only; raw headers, Skyline document and MaxQuant output carry no group | An author table giving genotype per Sample_N (or per plate well), or a methods section that states it |
| 2 | No mouse identifier per tubule; biological replicate column left out | Same. Table 3 states 3 mice per group | Mouse identifier per Sample_N |
| 3 | 55 numbered wells against 40 analysed tubules (20 + 20) | Table 3; raw and Skyline run lists | Which numbers were analysed, and what the other 15 are (other tubules, blanks, controls, exclusions) |
| 4 | That each of the 55 wells is one distinct tubule is not stated, although 55 source names assert 55 samples | Raw headers show 55 distinct plate wells; PRIDE says only "Single tubuli were lysed" | Confirmation of one tubule per well |
| 5 | S1 segment is stated for the Table 3 assay, not for each run number; organism part is "proximal tubule" | Table 3; PRIDE description | Confirmation that all 55 are S1 |
| 6 | Strain, sex, age or developmental stage not available | Not stated for the assayed mice in anything read | Article or preprint methods, or authors |
| 7 | Precursor mass tolerance (DDA) not available; no modifications or tolerances for PRM runs | parameters.txt has no precursor tolerance; the Skyline document declares no modifications | MaxQuant mqpar.xml; methods section for sample alkylation |

## Not read
- bioRxiv preprint doi:10.1101/194795: the bioRxiv API returned title and abstract; the PDF and JATS XML
  returned HTTP 429 (error 1015) again. Europe PMC (PPR24895) holds no full text.
- Article PDF: refused by the publisher (HTTP 403) in the earlier attempt; not retried.
- University of Cologne repository record (kups.ub.uni-koeln.de/18358): connection reset, one attempt.

Reading the preprint or article methods is the first thing to try; neither is known to contain a per-run table.

# PXD022227 is blocked: no sample map

No SDRF is published. The runs cannot be assigned to mice or preparations from the sources read.

## What was tried

- PRIDE record and file list, and the headers of all 39 deposited `.raw` files.
- Sample names of the deposited Scaffold file `Col4a5data.sf3`, and its protein lists per set.
  The names give genotype (Col4a5 or wild type), age group (young or aged), set (A, B, ECM) and a
  ` (n)` run suffix for the 35 `MR` runs.
- The article abstract (PMID 34049963), and open-access fractionation protocols of the same laboratory
  (PMC8849328, PMC10722381).
- The article full text was not read: `fullTextXML` returned HTTP 500, and the open-access mirror
  object for PMC8425653 does not exist (HTTP 404). A repository copy at radar.brookes.ac.uk was
  refused by this session's network.

## Two failed review rounds

1. Round 1: sets A, B and ECM were annotated as biological replicates 1-3, although their protein
   content differs systematically, as fractions would.
2. Round 2: the repair merged A, B and ECM into one source per genotype and age group and numbered the
   runs as gel-slice fractions. No source supports either. The reviewer found that runs within a set
   share too much (pairwise Jaccard 0.40-0.74, about 330-1600 proteins per run) to be consecutive
   slices of one lane, and they may be separate mice.

## What would unblock it

- The Methods and supplement of doi:10.1681/ASN.2020101442.
- From the authors: which run belongs to which mouse across sets A, B and ECM, and what A and B are.

Unverified lead from the second review (web-search summaries, full text not read): the article may
report five Col4a5-/- mice and littermates per group, and ages of 6-8 and 16-18 weeks. Neither is
evidence for an annotation until read in the article.

# PXD057355: BLOCKED (no SDRF built)

Mouse heart S-sulfhydration study (Antioxid Redox Signal, doi 10.1177/15230864261506191).

## Why blocked
The nine DIA runs (dia1-dia9.raw; internal names 20240116_JLJ_1_dia to _9_dia) carry no group information: the raw headers and
result.unique_genes_matrix.tsv give only the numbers. The paper compares several arms (wild type, CSE-deficient, D-galactose, NaHS),
so grouping by position would be a guess. The meaning of interaction1, interaction2 and site.raw samples is not stated either.

## Sources tried
PRIDE record; Europe PMC (abstract only, no open full text); publisher supplement page (HTTP 403); figshare search (nothing);
raw headers (Orbitrap Fusion Lumos, not LTQ as the PRIDE instrument field says); result matrix header.

## Needed to unblock
The paper's methods or a sample table assigning JLJ_1..9 to groups, and the input of the interaction and site runs.

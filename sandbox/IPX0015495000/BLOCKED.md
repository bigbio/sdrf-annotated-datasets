# BLOCKED: IPX0015495000 — enzyme conflict and no run mapping

No SDRF is provided. The digestion enzyme stated in the sample protocol is contradicted by the search protocol, and the six runs have no design mapping.

## What the deposit contains

- 6 raw files `25011502_TL_1.raw` … `25011502_TL_6.raw` on a Q Exactive HF.
- Sample protocol: anti-ATRIP immunoprecipitation from G2-synchronised HeLa chromatin fractions, SDS-PAGE, in-gel digestion with **chymotrypsin**.
- Data protocol: MaxQuant search with enzyme specificity set to **Trypsin/P**.
- Six serial `TL` runs with no statement of what differs between them (replicates, gel bands or fractions).

## Why no SDRF

`comment[cleavage agent details]` must name the protease; the sample preparation says chymotrypsin while the search settings say trypsin, and the deposit does not resolve which was used. The six runs also cannot be assigned as replicates or fractions.

## Unblock

The protease actually used for digestion, and a per-run table of replicate/fraction identity.

# BLOCKED: IPX0007405000 (PXD046489) — duplicate re-exports and undefined stage labels

No SDRF is provided. Four of the ten raw files look like re-exports of the other six, and the deposit never defines what `RE` and `D4` mean.

## What the deposit contains

- Ten raw files, all Orbitrap Exploris 480 by header (PX XML says LTQ Orbitrap Elite):
  - `phospho_yumi_DIA_2h_58_RE1.raw`, `RE2`, `RE3`;
  - `phospho_yumi_DIA_2h_58_D4-1.raw`, `D4-2`, `D4-3`;
  - timestamped duplicates: `RE1_20200621122706.raw`, `D4-1_20200621170920.raw`, `D4-2_20200621193802.raw`, `D4-3_20200621220739.raw`. These have sizes of 3184-3819 MB and share an identical size with the corresponding plain-named files (e.g. `D4-1_...` and `RE1_...` are both 3819.52 MB), consistent with re-exports of the same acquisitions.
- Two DIA-NN direct-DIA result params and no sample sheet or publication link; the sample-processing protocol states only phos-TiO2 phosphopeptide enrichment (no digestion enzyme). PX XML has no PubMed id.
- The closest publication (PMID 38615195, "Sucrose-associated SnRK1a1-mediated phosphorylation of Opaque2 modulates endosperm filling in maize") describes O2-OE/O2-SA/O2-SD lines, which do not obviously correspond to `RE` / `D4`; it is not linked by the dataset.

## Why no SDRF

The experiment is 6 unique acquisitions at most, but the four timestamped files cannot be distinguished as re-exports versus additional runs without the raw metadata, and including them would double-count samples. `RE` and `D4` are not defined (stage? genotype? replicate set?), so neither the factor nor the biological replicate can be built honestly.

## Unblock

Confirmation of which files are the analysed acquisitions (or that the timestamped files are re-exports), the meaning of RE and D4 (tissue stage/genotype), the number of biological replicates, and the digestion/enrichment protocol.

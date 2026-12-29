# PXD017289: blocked

Reason: failed-review. The second independent review failed after the one allowed repair pass, with two important findings open.
Unblock: a curator fixes both findings below and passes a new independent review.

1. Instrument. comment[instrument] is Q Exactive HF (study-level statement) for the ten 051618_R9delEVvsR9delDpb11OE_H1..H10
   runs (20 rows), but their MS2 spectra are low resolution (ion trap; checked on H1 and H5), which that instrument cannot produce.
   Step: set the instrument the data support (an ion-trap hybrid; 052118 used an Orbitrap Fusion with the same 32 NCE HCD) or
   `not available`, and record the disagreement as a conflict in the evidence manifest.
2. Bait tag. The 012918 and 052118 rows give Dpb11-3HA, which no source read states for these pull-downs, and it splits the
   bait factor from 051618 (Dpb11-HA) although both file names describe an R9delDpb11OE strain.
   Step: check strain table S5 of the published article (https://doi.org/10.15252/embj.2020104566); unless it gives the tag
   copy number for these experiments, drop the 3HA claim and use one consistent label.

The review also noted two minor findings (inferred technical-repeat numbering; inferred 091618 wild type), already described
in the evidence manifest. The draft SDRF (100 rows) is kept for reference. The review history is in the provenance record.

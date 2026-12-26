# PXD045868: BLOCKED (no SDRF built)

Deposit: 18 timsTOF Pro 2 DDA runs (`.d.zip`) plus 18 pepXML files. Specimen: conditioned medium (secretome) of HEK293F cells co-expressing
ADAMTS1 (vs catalytically inactive ADAMTS1 E402A) or ADAMTS5 (vs empty vector) with GPC6, analysed by duplex dimethyl TAILS (preTAILS and TAILS).

## Why blocked
1. Channel map not stated. Every run is a light/heavy dimethyl duplex. The paper assigns the labels only for the mouse heart experiment
   ("Knockout and control samples were labeled ... heavy or light formaldehyde respectively"); the medium experiment says labeling "was done as above",
   and it has no knockout. Supplementary Tables S3/S4 give ADAMTS1/EQ and ADAMTS5/vector fold changes without naming the labels.
2. Replicate structure not stated. Run names carry TS1_1..3 / preTAILS1..3 and TS5 TAILS1..3 with a further suffix _1, _2; no source says which are
   independent cultures and which are reinjections or preparation repeats. The pepXML list also has TS5 `_3` searches whose raw files are not deposited.

## Other notes for a later attempt
preTAILS and TAILS are separate analyses and would need separate SDRF files. TS1 and TS5 pepXML headers differ in search settings
(e.g. MSFragger 3.8 with trypsin cutting before P in TS1_GPC6_preTAILS1; MSFragger 3.6, trypsin not before P, in TS5_GPC6_TAILS1_1).
The paper's mouse heart TAILS data are PXD045706, not this accession.

## Sources read
PRIDE record and file list; full text (PMC11526477); supplementary PDF from the PMC open-access bucket (text search); headers of the pepXML files
TS1_1_GPC6_TAILS, TS1_GPC6_preTAILS1, TS5_GPC6_TAILS1_1, TS5_GPC6_TAILS1_3; requests for TS1_1_GPC6_TAILS and TS5_GPC6_preTAILS1_3 returned no header text.

## What would unblock it
The authors' light/heavy assignment per experiment, and the meaning of the replicate numbers in the run names.

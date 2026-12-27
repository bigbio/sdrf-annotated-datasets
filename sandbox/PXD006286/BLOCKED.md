# PXD006286: BLOCKED

Reason: the iTRAQ 8-plex channel-to-sample map and the number of patients are not available in any public source I can read. Without them the SDRF would need invented channel assignments.

## What was checked
- PRIDE record: https://www.ebi.ac.uk/pride/archive/projects/PXD006286. The protocol says lesional skin from HHD patients (count not given) and three healthy volunteers, labelled with iTRAQ 8-plex, 8 SCX fractions, Q Exactive. "Peptide mixtures from each group" were labelled, with no channel list.
- Files: P12214F1.zip (1 GB, holds P12214F1.raw) and P12214F8.msf. The .msf is a truncated SQLite file ("database disk image is malformed"). Its readable text shows eight fraction files (P12214F1..F8.raw), reporter quantification configured as iTRAQ 4plex (114, 115 only) although the reagent is 8-plex, and no sample or channel names.
- Paper (Zhang et al., J Cell Biochem 2018, PMID 30506709, doi:10.1002/jcb.27662): Europe PMC has no full text and no supplement (inEPMC=N, hasSuppl=N). Unpaywall reports no open-access copy. The publisher page answered HTTP 403 and was not worked around.
- A Europe PMC search for the accession PXD006286 returned no other paper.

## What would unblock it
The paper's Methods or a supplement giving the number of HHD patients and which iTRAQ channels (113-121) carry the patients and the controls (or the pooling scheme). Licensed access to the paper would be enough.
